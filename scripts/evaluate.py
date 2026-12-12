
import json
import re
import time
from pathlib import Path

from ask_policy import retrieve_chunks, generate_answer, SCORE_THRESHOLD

BASE_DIR = Path(__file__).resolve().parent.parent
QUESTIONS_FILE = BASE_DIR / "data" / "evaluation_questions.json"
RESULTS_FILE = BASE_DIR / "data" / "evaluation_results.json"

# Common words that do not help us compare answer meaning.
STOP_WORDS = {
    "the", "a", "an", "is", "are", "was", "were", "to", "of",
    "and", "or", "in", "on", "at", "for", "by", "with", "from",
    "what", "when", "who", "how", "should", "must", "may",
    "can", "be", "it", "this", "that", "their", "they"
}


def get_keywords(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {
        word for word in words
        if word not in STOP_WORDS and len(word) > 2
    }


def answer_found(expected, actual):
    expected_words = get_keywords(expected)
    actual_words = get_keywords(actual)

    if not expected_words:
        return False

    matched = expected_words.intersection(actual_words)
    coverage = len(matched) / len(expected_words)

    return coverage >= 0.50


def is_refusal(answer):
    refusal_phrases = [
        "could not find",
        "cannot find",
        "not found in the provided",
        "not available in the provided",
        "does not provide",
        "does not contain",
        "insufficient information"
    ]

    answer_lower = answer.lower()
    return any(phrase in answer_lower for phrase in refusal_phrases)


def main():
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    results = []

    total_answerable = sum(
        1 for item in questions if item["answerable"]
    )
    total_unanswerable = len(questions) - total_answerable

    answer_correct_count = 0
    source_correct_count = 0
    refusal_correct_count = 0

    print("=" * 60)
    print("BRIGHT FUTURE SCHOOL - AUTOMATED EVALUATION")
    print("=" * 60)
    print(f"Total questions: {len(questions)}")
    print("Evaluation started...\n")

    for item in questions:
        question_id = item["id"]
        question = item["question"]
        answerable = item["answerable"]

        print(f"Testing question {question_id}/{len(questions)}...")

        try:
            start_time = time.perf_counter()

            retrieved = retrieve_chunks(question)

            if not retrieved or retrieved[0]["score"] < SCORE_THRESHOLD:
                answer = (
                    "I could not find reliable information about "
                    "this question in the provided school policies."
                )
            else:
                answer = generate_answer(question, retrieved)

            elapsed = time.perf_counter() - start_time

            refused = is_refusal(answer)

            if answerable:
                answer_ok = (
                    not refused
                    and answer_found(item["expected_answer"], answer)
                )

                source_ok = any(
                    result["document"] == item["expected_document"]
                    and result["page"] == item["expected_page"]
                    for result in retrieved
                )

                if answer_ok:
                    answer_correct_count += 1

                if source_ok:
                    source_correct_count += 1

            else:
                answer_ok = None
                source_ok = None

                if refused:
                    refusal_correct_count += 1

            results.append({
                "id": question_id,
                "question": question,
                "answerable": answerable,
                "expected_answer": item["expected_answer"],
                "actual_answer": answer,
                "expected_document": item["expected_document"],
                "expected_page": item["expected_page"],
                "retrieved_sources": [
                    {
                        "document": result["document"],
                        "page": result["page"],
                        "score": round(result["score"], 3)
                    }
                    for result in retrieved
                ],
                "answer_correct": answer_ok,
                "source_correct": source_ok,
                "refusal_correct": refused if not answerable else None,
                "response_time_seconds": round(elapsed, 2)
            })

            print("Completed.")
            print("-" * 40)

        except Exception as error:
            print(f"ERROR: {error}")

            results.append({
                "id": question_id,
                "question": question,
                "answerable": answerable,
                "error": str(error),
                "answer_correct": False if answerable else None,
                "source_correct": False if answerable else None,
                "refusal_correct": False if not answerable else None
            })

    answer_accuracy = (
        answer_correct_count / total_answerable * 100
        if total_answerable else 0
    )

    source_accuracy = (
        source_correct_count / total_answerable * 100
        if total_answerable else 0
    )

    refusal_accuracy = (
        refusal_correct_count / total_unanswerable * 100
        if total_unanswerable else 0
    )

    summary = {
        "total_questions": len(questions),
        "answerable_questions": total_answerable,
        "unanswerable_questions": total_unanswerable,
        "answer_accuracy_percent": round(answer_accuracy, 2),
        "source_accuracy_percent": round(source_accuracy, 2),
        "refusal_accuracy_percent": round(refusal_accuracy, 2)
    }

    output = {
        "summary": summary,
        "results": results
    }

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4, ensure_ascii=False)

    print("\n" + "=" * 60)
    print("EVALUATION SUMMARY")
    print("=" * 60)
    print(f"Answer accuracy:   {answer_accuracy:.2f}%")
    print(f"Source accuracy:   {source_accuracy:.2f}%")
    print(f"Refusal accuracy:  {refusal_accuracy:.2f}%")
    print(f"\nResults saved to: {RESULTS_FILE}")


if __name__ == "__main__":
    main()
