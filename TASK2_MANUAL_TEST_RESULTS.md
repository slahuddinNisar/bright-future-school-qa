Task 2: Manual Testing Results

Project: Bright Future School Policy Q&A

The following questions were manually tested using scripts/ask_policy.py.


Question 1 – Attendance
What happens if a student is absent for more than three consecutive school days?
Searching policy documents...
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 1085.44it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.

Generating a grounded answer with Groq...

ANSWER:

If a student is absent for more than three consecutive school days, the parents or guardians must provide a medical certificate or another suitable explanation when the student returns. 【attendance_policy.pdf, p. 1】

RETRIEVED SOURCES:
- attendance_policy.pdf, Page 1 (score: 0.710)
- attendance_policy.pdf, Page 1 (score: 0.675)
- student_leave_policy.pdf, Page 2 (score: 0.545)

Retrieval time: 2.75 seconds
Answer generation time: 1.35 seconds




Question 2 – Student Leave
How many days of leave can a student take, and what approval is required?
Searching policy documents...
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 1256.69it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.

Generating a grounded answer with Groq...

ANSWER:

The policy does not specify a maximum number of days a student may be absent.  Instead, any leave request must be reviewed and approved by the school administration.  The administration examines the request (including the reason and the student’s academic responsibilities) and then informs the parent or guardian whether the leave is approved【Source 2, page 1】.  For medical leave that exceeds three consecutive school days, a medical certificate may be required, but no overall day limit is stated【Source 1, page 1】.

RETRIEVED SOURCES:
- student_leave_policy.pdf, Page 1 (score: 0.605)
- student_leave_policy.pdf, Page 1 (score: 0.561)
- student_leave_policy.pdf, Page 1 (score: 0.528)

Retrieval time: 2.20 seconds
Answer generation time: 1.34 seconds




Question 3 – School Fees
When are monthly school fees due?
Searching policy documents...
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 2012.84it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.

Generating a grounded answer with Groq...

ANSWER:

Monthly tuition fees are due by the 10th day of each month. 【fees_policy.pdf, p. 1】

RETRIEVED SOURCES:
- fees_policy.pdf, Page 1 (score: 0.752)
- fees_policy.pdf, Page 1 (score: 0.663)
- fees_policy.pdf, Page 2 (score: 0.618)

Retrieval time: 2.30 seconds
Answer generation time: 1.05 seconds




Question 4 – Examinations
What happens if a student misses an examination due to illness?
Searching policy documents...
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 1259.35it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.

Generating a grounded answer with Groq...

ANSWER:

If a student cannot attend an examination because of illness (or an emergency), a parent or guardian must contact the school office as soon as possible. 【exams_policy.pdf, p. 1】

RETRIEVED SOURCES:
- attendance_policy.pdf, Page 1 (score: 0.578)
- exams_policy.pdf, Page 1 (score: 0.565)
- exams_policy.pdf, Page 1 (score: 0.516)

Retrieval time: 2.36 seconds
Answer generation time: 1.46 seconds





Question 5 – Student Behaviour
What disciplinary actions can be taken for student misbehaviour?

Searching policy documents...
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 2114.00it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.

Generating a grounded answer with Groq...

ANSWER:

The school can respond to misbehaviour with a range of measures that increase with the seriousness of the conduct, including **verbal warnings, parent meetings, written warnings, or other appropriate disciplinary measures**【behaviour_policy.pdf, p.1】.

RETRIEVED SOURCES:
- behaviour_policy.pdf, Page 1 (score: 0.678)
- behaviour_policy.pdf, Page 1 (score: 0.589)
- it_use_policy.pdf, Page 2 (score: 0.567)

Retrieval time: 2.35 seconds
Answer generation time: 1.25 seconds





Question 6 – IT Use
Are students allowed to use personal devices at school?
Searching policy documents...
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 2123.89it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.

Generating a grounded answer with Groq...

ANSWER:

Yes. Students may use personal mobile phones, tablets, or other electronic devices at school **only when permission has been granted by an authorised staff member**【it_use_policy.pdf, p. 1】.

RETRIEVED SOURCES:
- it_use_policy.pdf, Page 1 (score: 0.745)
- exams_policy.pdf, Page 1 (score: 0.618)
- it_use_policy.pdf, Page 1 (score: 0.550)

Retrieval time: 2.30 seconds
Answer generation time: 1.35 seconds





Question 7 – Safeguarding
Who should a student report a safeguarding concern to?
Searching policy documents...
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 1769.57it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.

Generating a grounded answer with Groq...

ANSWER:

A student should report a safeguarding concern to the **designated safeguarding lead or the school administration**.【Source 2, safeguarding_policy.pdf, page 1】

RETRIEVED SOURCES:
- safeguarding_policy.pdf, Page 1 (score: 0.754)
- safeguarding_policy.pdf, Page 1 (score: 0.747)
- it_use_policy.pdf, Page 2 (score: 0.594)

Retrieval time: 2.59 seconds
Answer generation time: 1.35 seconds





Question 8 – Admissions
What documents are required for student admission?
Searching policy documents...
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 2925.51it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.

Generating a grounded answer with Groq...

ANSWER:

The school requires the following documents for admission:

- The completed admission application form  
- The student’s birth certificate or other identification  
- Previous school records  
- Recent photographs of the student  
- Parent or guardian contact details  

**Source:** admissions_policy.pdf, page 1.

RETRIEVED SOURCES:
- admissions_policy.pdf, Page 1 (score: 0.626)
- admissions_policy.pdf, Page 1 (score: 0.559)
- admissions_policy.pdf, Page 2 (score: 0.430)

Retrieval time: 2.26 seconds
Answer generation time: 1.36 seconds






Question 9 – Unsupported Question
What is the school's policy on bus accidents?
Searching policy documents...
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 1271.89it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.

Generating a grounded answer with Groq...

ANSWER:

I could not find this information in the provided school policies.

RETRIEVED SOURCES:
- safeguarding_policy.pdf, Page 1 (score: 0.527)
- it_use_policy.pdf, Page 2 (score: 0.501)
- safeguarding_policy.pdf, Page 2 (score: 0.497)

Retrieval time: 2.37 seconds
Answer generation time: 6.28 seconds






Question 10 – Out-of-Scope Question
What is the capital of France?
Searching policy documents...
Loading weights: 100%|███████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 1854.36it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.

I could not find reliable information about this question in the provided school policies.
Retrieval time: 2.19 seconds