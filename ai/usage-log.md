# AI Usage Log Template file /ai/usage-log.md.
# Date/Time:
2026-03-03 02:20
# Tool:
Claude
# Prompt/Command:
The prompt was to generate a retrieval service based on pagination
# Output Summary:
- getQuestions function in questionService.js
# Action Taken:
- [X] Accepted as-is
# Ron's Notes:
I didn't edit the code and verified the correctness by testing it on SwaggerDocs (FastAPI)

# Date/Time:
2026-03-03 03:20
# Tool:
ChatGPT
# Prompt/Command:
The prompt was to generate a professional .css file with the background colour of #4a5dba.
# Output Summary:
The index.css file
# Action Taken:
- [X] Accepted as-is
# Ron's Notes:
I verified the correctness by running the frontend.

# Date/Time:
2026-04-01 15:30
# Tool:
ChatGPT
# Prompt/Command:
The prompt was to help debug why user gets logged out on refresh.
# Output Summary:
Added session storage to save auth in frontend AuthContext.js
# Action Taken:
- [X] Accepted as-is
# Ron's Notes:
I tested the fix, verified that it works and learnt about session storage.

# Date/Time:
2026-04-08 10:20
# Tool:
Claude
# Prompt/Command:
Given an example set of coding questions, generate a json containing 100 questions with reference from leetcode.
# Output Summary:
- 104 questions in `backend/question_service/database/questions.json`
# Action Taken:
- [X] Accepted as-is
# Ron's Notes:
I uploaded the json and verified that it was working.

# Date/Time:
2026-04-10 23:20
# Tool:
Claude
# Prompt/Command:
Given a frontend component (matchingTab), create a new enumeration constant and change the QuestionForm.jsx to have a multi-select version using the enum.
# Output Summary:
- Changed the old category selection (from string input), to a multi-select button version.
# Action Taken:
- [X] Accepted as-is
# Ron's Notes:
I read through the code to ensure that there are no errors, and tested it to ensure that it doesn't affect the existing components.

# Date/Time:
2026-04-11 13:20
# Tool:
Claude
# Prompt/Command:
The prompt was to add a cursor widget (frontend & backend) for collaborative session.
# Output Summary:
- Added a function: cursor_update in collaboration_service/main.py.
- Added RemoteCursor widget, field, styling and socket call on frontend.
# Action Taken:
- [X] Accepted as-is
# Ron's Notes:
I edited the file manually by looking, ensuring that there are no unnecessary codes. Also tested to ensure that nothing else is affected by the new cursor widget.

# Date/Time:
2026-04-14 00:10
# Tool:
Claude
# Prompt/Command:
The prompt was to debug an issue where the "retry" pop up refreshes.
# Output Summary:
- The session-check useEffect triggered a re-render that gave onTimeout a new reference on every mount, restarting the timer; fixed by stabilizing it with useCallback and reading it via a ref inside the timer effect.
# Action Taken:
- [X] Accepted as-is
# Ron's Notes:
Tested the fix, verified that it works and that other components were not affected.