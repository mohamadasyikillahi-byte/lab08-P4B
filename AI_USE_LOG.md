# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: <e.g. Lab 4>
- Student name: MOHAMAD ASYIK ILLAHI BIN NASRUDDIN 
- Matric no: A24CS0113
- Group ID:  n/a
- AI level: 1 
- Tools cited: Anthropic (2026). Claude (Claude Sonnet 5.5). Retrieved 13 December 2026 from https://claude.ai

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 13/12/2026 3:00PM
- Tool: <Tool name, version, access date and URL (UTM citation format)>
- Purpose: Hint and Review
- Prompt: guide me finish each task
- Output: T1: cpm

Use the plan above, then:

powershell
python -m pytest -k cpm
git add .
git commit -m "T1: add cpm"
T2: log2p
Make a float array from x.
Raise ValueError if any value is negative.
Raise ValueError if the pseudocount is zero or below.
Add the pseudocount and take the base-2 log (np.log2).

Check: python -m pytest -k log2p

T3: zscore_rows
Make a float array.
Get the mean of each row, with keepdims=True.
Get the std of each row the same way.
Subtract the mean.
Divide with np.divide, using its out= and where= options so zero-variance rows stay 0.

Trap: try the row [0.1, 0.1, 0.1]. Its values are equal, but floating-point rounding may give a tiny non-zero std. Is std > 0 enough? Look up np.ptp (max minus min).

Check: python -m pytest -k zscore

T4: top_variable
Get the variance of each row.
Get the sorted indices, largest first (np.argsort, kind="stable").
Keep the first n using a slice. What does slicing do if n is too big?

- Verified by: ran pytes
- My change: function code accepted 
- Used in: in arrays.py file 


