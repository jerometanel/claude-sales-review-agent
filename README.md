# Sales Review Agent (Claude Agent SDK)

An AI agent that reviews weekly retail sales by market, finds the biggest drop, and explains the cause by splitting the change into traffic, conversion and average transaction value (ATV).

Built in Python with the Claude Agent SDK. The data in `sales.csv` is synthetic.

## How it works

The agent runs a loop: it plans, runs Python code on the data, reads the result, and repeats until it can answer.

| Part | Where it is set |
|---|---|
| Rules and output format | `instructions.txt`, passed as the system prompt |
| Tools | `Read` and `Bash` (runs Python for every calculation) |
| Budget | `max_turns=10` |
| Trigger | `Run the review.` |

Method: data quality checks, then conversion and ATV per market, then an LMDI split so the three drivers add up exactly to the total change.

## Run it

A typical run takes 3 turns and costs about USD 0.14. See `sample_output.txt` for a full report.

To run it yourself:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install claude-agent-sdk pandas
    export ANTHROPIC_API_KEY=your-key
    python agent.py

## Evaluation

Before trusting the agent, I tested it on four tricky files and wrote the expected behaviour before each run.

| Test | What it checks | Result |
|---|---|---|
| Missing value | Does not invent data, still gives a partial answer | Pass |
| Missing week | Does not hide a market it cannot compare | Pass |
| All markets grow | Does not force a "drop" when there is none | Pass |
| Tie on % | Handles an unclear definition of "biggest" | Pass, and led to a clearer rule |

The tests also found two gaps in my own instructions: "biggest drop" was not defined, and the staleness check looked at upload time instead of the data period. The first is fixed in `instructions.txt`. The second needs real dates in the data.

## What I learned

* Agents need a clear stopping rule and a step budget, or they keep going.
* All maths should run in code. A model can sound confident and still be wrong.
* Test the guardrails, not just the main answer.
