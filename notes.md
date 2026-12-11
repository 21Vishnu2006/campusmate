# CampusMate notes

## Naive RAG baseline

| Question | Answer | Correct? |
|---|---|---|
| What is the minimum attendance required? |  According to the context, the minimum attendance required is 75 percent. | Yes |
| What are the exam rules? |According to the provided context, the exam rules are: 1. Bags, notes, and unauthorised electronic devices should be stored as directed by the invigilator. 2. Students should verify the course code and examination details printed on the question paper. 3. Communication between candidates, copying, impersonation, or use of unauthorised materials is prohibited. 4. Candidates should not leave the examination hall during the initial period specified by the chief superintendent. 5. Students should hand over the answer booklet before leaving the examination hall. 6. Absence and re-examination: A student who misses an examination should contact the examination office and consult the published rules. 7. Demo limitation: The exact credit total is programme-specific and should be verified from the approved curriculum.| Yes |
| Who won the cricket world cup? | According to the context, there is no mention of cricket... | Partly (should say "I don't know") |

## Problems
- Demo notice chunk ranks high for attendance questions
- Cricket question: it did not say "I don't know". It said the context has no mention of cricket, and added a made-up line about "the conversation".
- Exam rules answer included an unrelated line about credit totals (noise from retrieved chunks)