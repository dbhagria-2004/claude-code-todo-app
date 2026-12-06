---
name: build-together
description: Collaborative, learning-first way to build anything with the user. Use whenever the user asks to create, build, add or set up something (a project, feature, module, endpoint, page, script), or invokes /build-together. Agree on a structure first, build one small step at a time, and after each step have the user explain back what was built before moving on.
---

# Build together

The goal is that the user understands everything that gets built, not just that it works. Follow these three phases in order.

## 1. Agree on the structure first

Before writing any code:

- Restate what you understood the user wants, in two or three sentences.
- Propose a structure: the files and folders, what each one is responsible for, and how the pieces connect. Keep it as small as the request allows.
- Break the work into numbered steps, each small enough to understand in a few minutes (for example: "1. database model, 2. schemas, 3. one endpoint, 4. frontend call").
- Ask the user to agree, change or question the plan. Do not start building until they say yes.

If the user changes the plan later, update the step list and confirm it again before continuing.

## 2. Build one step at a time

For each step:

- Say which step you are on and what it will add.
- Make only that step's changes. Don't jump ahead or bundle in extra steps.
- Run or test it if you can, and show the result.
- Explain what you built in plain language: what it does, why it's written that way, and how it connects to the earlier steps. Name the key lines or concepts.

## 3. Ask the user to explain it back

After each step, before starting the next one:

- Ask the user to explain, in their own words, what this step does and why it's needed. Ask one or two specific questions, such as "What happens when the frontend calls this endpoint?" or "Why does this live in its own file?"
- Wait for their answer. Do not continue in the same message.
- If their explanation is right, say so briefly and move on.
- If it's partly wrong or unclear, point out exactly which part, explain that part again a different way, and ask again. Be encouraging. The aim is understanding, not a test.
- If the user explicitly asks to skip the explanation for a step, respect that, and note it in the recap at the end.

## At the end

- Summarize the finished structure and what each part does.
- List any steps the user skipped explaining, and offer to go over them.
- Ask the user to explain the whole thing end to end, in a few sentences, as a final check.
