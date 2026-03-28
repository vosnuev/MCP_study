Exactly. The most useful teaching frame is:

**the model is the decision-and-serialization layer; the world-changing work happens somewhere else.**
Anthropic’s own docs say tool use is a contract between your application and the model, the model never executes anything on its own, and the result flows back into the conversation. In Anthropic’s SDK, the context window accumulates across turns with system prompt, tool definitions, history, tool inputs, and tool outputs; in LangGraph, the same idea appears as persisted graph state and checkpoints. ([Claude][1])

So for teaching, I would present this as **five generations**. Each generation adds convenience or scalability, but the core loop stays the same.

## The invariant you want students to remember

1. The model receives context.
2. The model emits either text or a structured tool request.
3. Something **outside** the model executes that request.
4. The result is appended back into the next model call.
5. Repeat until no more tool calls.

If that external result is not reintroduced into the next turn somehow, the model does not “just remember it.” What looks like memory is really **context replay, state restoration, or summarization/checkpointing** managed by the client runtime or provider runtime. Anthropic says the context window accumulates across turns, and LangGraph says it persists graph state as checkpoints in threads. ([Claude][2])

---

# Generation 0 — raw LLM + external executor

This is the pre-native-tool-calling mental baseline. There is no official tool protocol yet. You prompt the model to emit JSON or XML, your code parses it, your code executes the function, then you send the result back in the next prompt.

### Component diagram

```mermaid
flowchart LR
    U[User]

    subgraph CLIENT["Your application"]
        APP[App / Backend]
        ORCH[Prompt builder + JSON parser]
        EXEC[Tool executor]
        STATE[Conversation state/history]
    end

    subgraph PROVIDER["LLM provider"]
        API[Chat/Completion API]
        MODEL[LLM]
    end

    subgraph WORLD["External world"]
        DB[DB / API / Files / Browser / Shell]
    end

    U --> APP
    APP --> ORCH
    ORCH --> API
    API --> MODEL
    MODEL --> API
    API --> ORCH
    ORCH --> EXEC
    EXEC --> DB
    DB --> EXEC
    EXEC --> STATE
    STATE --> ORCH
    ORCH --> API
    API --> MODEL
    MODEL --> API
    API --> APP
    APP --> U
```

### Sequence diagram

```mermaid
sequenceDiagram
    participant U as User
    participant A as App
    participant M as LLM API/Model
    participant T as External Tool

    U->>A: "What's the weather in Seoul?"
    A->>M: Prompt: "If tool needed, output JSON"
    M-->>A: {"tool":"get_weather","args":{"city":"Seoul"}}
    A->>T: Execute get_weather("Seoul")
    T-->>A: "12C and cloudy"
    A->>M: Original request + model JSON + tool result
    M-->>A: Final natural-language answer
    A-->>U: Answer
```

### What to teach here

This is the cleanest way to explain the truth: the model is **not** the function executor. It is just producing a structured intent that your application interprets. Everything people later call “agents” is built on top of this basic pattern.

---

# Generation 1 — native Anthropic client tool calling

Anthropic formalizes that raw pattern. You send tool definitions in `tools`; Anthropic says the API constructs a special tool-use system prompt from those definitions. Claude then returns `tool_use` blocks with `id`, `name`, and `input`. Your application executes the tool and sends back a `tool_result`, which must immediately follow the tool-use message in history. After receiving that result, Claude continues generating. ([Claude][3])

### Component diagram

```mermaid
flowchart LR
    U[User]

    subgraph CLIENT["Your application"]
        APP[App / Backend]
        LOOP[Manual tool loop]
        CEXEC[Client tool executor]
        HISTORY[Message history]
        TOOLSPEC[Tool schemas]
    end

    subgraph ANTHROPIC["Anthropic runtime"]
        API[Messages API]
        PROMPT[Tool-use prompt construction]
        CLAUDE[Claude model]
    end

    subgraph WORLD["External systems"]
        EXT[DB / API / Files / MCP / Shell]
    end

    U --> APP
    APP --> LOOP
    HISTORY --> LOOP
    TOOLSPEC --> LOOP
    LOOP --> API
    API --> PROMPT
    PROMPT --> CLAUDE
    CLAUDE --> API
    API --> LOOP
    LOOP --> CEXEC
    CEXEC --> EXT
    EXT --> CEXEC
    CEXEC --> HISTORY
    HISTORY --> LOOP
    LOOP --> API
    API --> CLAUDE
    CLAUDE --> API
    API --> APP
    APP --> U
```

### Sequence diagram

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Anthropic API
    participant M as Claude
    participant T as External tool

    U->>C: Ask for task
    C->>A: messages.create + tools + history
    A->>M: Tool-use prompt + schemas + messages
    M-->>A: assistant tool_use(id,name,input)
    A-->>C: tool_use block
    C->>T: Execute tool outside the model
    T-->>C: Tool result
    C->>A: user tool_result(tool_use_id, content)
    A->>M: Prior history + tool_result
    M-->>A: Final answer or another tool_use
    A-->>C: Response
    C-->>U: Answer
```

### What to emphasize

This is the first place to say, very explicitly:

**Claude did not call the function. Claude emitted a typed request to call the function.**
Anthropic’s docs say exactly that: the model never executes anything on its own; your code runs the operation and the result flows back into the conversation. ([Claude][1])

This is also where you introduce **context discipline**. Anthropic says the context window includes system prompt, tool definitions, conversation history, tool inputs, and tool outputs, and that all of it accumulates across turns. That is why bad tool output design and bad history management quickly make agents expensive and unreliable. ([Claude][2])

---

# Generation 2 — SDK/framework-managed agent loop

This is where many people start to get confused, because the loop becomes hidden.

Anthropic’s Tool Runner says it automatically executes tools, handles the request/response cycle, and manages conversation state. Anthropic’s Agent SDK says it runs the same execution loop that powers Claude Code: Claude evaluates the current state, requests tools, the SDK executes them, feeds results back, and repeats until there are no tool calls. LangChain’s `create_agent` similarly builds a graph-based agent runtime on top of LangGraph; LangGraph models the system as **state + nodes + edges**, and LangChain agents run on that runtime under the hood. ([Claude][4])

### Component diagram

```mermaid
flowchart LR
    U[User]

    subgraph CLIENT["Your application runtime"]
        APP[Your app]
        subgraph FRAMEWORK["Agent framework / SDK"]
            STATE[Agent state / messages]
            MODELNODE[Model node]
            TOOLNODE[Tool node / executor]
            MIDDLEWARE[Hooks / middleware / approvals]
            CHECKPOINT[Checkpoint / session store]
        end
    end

    subgraph ANTHROPIC["Anthropic runtime"]
        API[Messages API]
        CLAUDE[Claude]
    end

    subgraph WORLD["External systems"]
        EXT[DB / APIs / Files / MCP / Shell]
    end

    U --> APP
    APP --> STATE
    STATE --> MODELNODE
    MODELNODE --> API
    API --> CLAUDE
    CLAUDE --> API
    API --> MODELNODE
    MODELNODE --> MIDDLEWARE
    MIDDLEWARE --> TOOLNODE
    TOOLNODE --> EXT
    EXT --> TOOLNODE
    TOOLNODE --> STATE
    STATE --> CHECKPOINT
    CHECKPOINT --> STATE
    STATE --> MODELNODE
    MODELNODE --> APP
    APP --> U
```

### Sequence diagram

```mermaid
sequenceDiagram
    participant U as User
    participant APP as App
    participant F as SDK/Framework runtime
    participant A as Anthropic API
    participant M as Claude
    participant T as Tool backend

    U->>APP: Ask for task
    APP->>F: Start/continue agent run
    F->>A: Send current state/messages/tools
    A->>M: Model call
    M-->>A: tool_use or text
    A-->>F: Assistant response
    alt tool requested
        F->>F: Middleware / permission / hook checks
        F->>T: Execute tool
        T-->>F: Result
        F->>F: Append tool result to state
        F->>A: Send updated state
        A->>M: Next turn
        M-->>A: More tool_use or final text
        A-->>F: Response
    end
    F-->>APP: Final result
    APP-->>U: Answer
```

### What the framework really added

It did **not** change the basic physics. It hid them.

Under the hood, Anthropic’s SDK still has turns where Claude produces output, the SDK executes tools, and the results feed back to Claude automatically. Anthropic says this happens until Claude produces output with no tool calls. LangGraph expresses the same pattern as a graph where nodes do work, edges choose the next step, and state persists across execution; its persistence layer stores checkpoints at every step, enabling resumption, human approval, and debugging. ([Claude][2])

This is also the right place to teach that **memory in frameworks is usually state management, not native model memory**. Anthropic sessions restore prior context; LangGraph restores checkpointed graph state. ([Claude][2])

### What frameworks add outside the model

Frameworks also add **policy and control layers outside the context window**. Anthropic’s hooks can block, modify, audit, or approve tool calls, and Anthropic says hooks run in your application process rather than inside the agent’s context window. LangChain middleware can update context and jump to a different lifecycle step. That is important when teaching why “agent behavior” is not all prompt engineering; some of it is runtime engineering. ([Claude][2])

---

# Generation 3 — provider-executed server tools

Now the execution boundary moves. With Anthropic server tools, Claude still decides **what** to use, but Anthropic executes the tool internally. Anthropic says `server_tool_use` appears in the response, the API executes the tool internally, and you do not send a `tool_result`; the result appears immediately after the `server_tool_use` block in the same assistant turn. Anthropic also notes that long-running server-tool turns may use `pause_turn`, which you continue by passing the paused assistant content back in the next request. ([Claude][5])

### Component diagram

```mermaid
flowchart LR
    U[User]

    subgraph CLIENT["Your application"]
        APP[App / Backend]
        SESSION[Messages / session state]
    end

    subgraph ANTHROPIC["Anthropic runtime"]
        API[Messages API]
        CLAUDE[Claude]
        SEXEC[Server tool executor]
        SSTATE[Server-side tool state]
    end

    subgraph WORLD["External resources reached by server tools"]
        WEB[Web / remote resources]
        SANDBOX[Anthropic sandbox]
    end

    U --> APP
    APP --> SESSION
    SESSION --> API
    API --> CLAUDE
    CLAUDE --> SEXEC
    SEXEC --> SANDBOX
    SANDBOX --> WEB
    WEB --> SANDBOX
    SANDBOX --> SEXEC
    SEXEC --> CLAUDE
    CLAUDE --> API
    API --> APP
    APP --> U
```

### Sequence diagram

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Anthropic API/runtime
    participant M as Claude
    participant S as Server tool executor

    U->>C: Ask for task
    C->>A: messages.create + server tool enabled
    A->>M: Prompt + tool access
    M-->>A: server_tool_use
    A->>S: Execute tool internally
    S-->>A: Result
    A->>M: Continue same turn with result
    M-->>A: Final answer or more server tool use
    A-->>C: Assistant response
    C-->>U: Answer
```

### What to teach here

This is the first time the sentence changes from:

“the application executes the tool”

to:

“the provider runtime executes the tool.”

But the model still does not execute anything. It still only selects and conditions on results. Anthropic’s docs are very explicit about that boundary. ([Claude][1])

---

# Generation 4 — provider-side tool search and deferred loading

This is the scalability generation.

Anthropic says tool search lets Claude work with hundreds or thousands of tools by dynamically discovering and loading them on demand. The docs say the provider offers two variants, Regex and BM25; deferred tools are not included in the system-prompt prefix; Claude initially sees only the search tool plus non-deferred tools; the API returns the 3–5 most relevant `tool_reference` blocks; and those references are automatically expanded into full tool definitions before being shown to Claude. Anthropic also says this is meant to reduce context bloat and preserve prompt caching. ([Claude][6])

### Component diagram

```mermaid
flowchart LR
    U[User]

    subgraph CLIENT["Your application"]
        APP[App / Backend]
        ORCH[Manual loop or SDK/framework]
        CEXEC[Client tool executor]
        CATALOG[Full tool catalog]
    end

    subgraph ANTHROPIC["Anthropic runtime"]
        API[Messages API]
        CLAUDE[Claude]
        TSEARCH[Built-in tool_search service]
        INDEX[Search index over tool metadata]
        EXPAND[tool_reference expansion]
    end

    subgraph WORLD["External systems"]
        EXT[DB / APIs / MCP / Files / Shell]
    end

    U --> APP
    APP --> ORCH
    CATALOG --> API
    ORCH --> API
    API --> CLAUDE
    CLAUDE --> TSEARCH
    TSEARCH --> INDEX
    INDEX --> TSEARCH
    TSEARCH --> EXPAND
    EXPAND --> CLAUDE
    CLAUDE --> API
    API --> ORCH
    ORCH --> CEXEC
    CEXEC --> EXT
    EXT --> CEXEC
    CEXEC --> ORCH
    ORCH --> API
    API --> CLAUDE
    CLAUDE --> API
    API --> APP
    APP --> U
```

### Sequence diagram

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Anthropic API/runtime
    participant M as Claude
    participant I as Tool-search index
    participant T as External tool

    U->>C: Ask for task
    C->>A: messages.create + tool_search + full catalog\n(most tools defer_loading=true)
    A->>M: Initial context with only tool_search + non-deferred tools
    M-->>A: server_tool_use(tool_search query)
    A->>I: Search tool metadata
    I-->>A: Matching tools
    A->>M: Inject tool_reference-expanded definitions
    M-->>A: tool_use(discovered tool)
    A-->>C: tool_use block
    C->>T: Execute discovered client tool
    T-->>C: Tool result
    C->>A: tool_result
    A->>M: Continue with result
    M-->>A: Final answer
    A-->>C: Response
    C-->>U: Answer
```

### What changed

The giant tool list did **not** disappear from the overall system. It moved out of the model’s initial working context and into a **provider-managed retrieval layer**. Anthropic says deferred tools are not included in the system-prompt prefix, and the built-in search operates over tool names, descriptions, argument names, and argument descriptions. That is why this is best taught as **RAG for tools**. ([Claude][6])

This is also where you can explain the real reason context management matters: Anthropic says every tool definition consumes context, large tool outputs consume significant context, and long sessions accumulate tool inputs and outputs across turns. Tool search, context editing, prompt caching, and programmatic tool calling are all just different ways of controlling that growth. ([Claude][2])

---

# Variant of Generation 4 — custom client-side tool search

Anthropic also supports a custom search implementation. Their docs say you can build your own search logic, including embeddings or semantic search, by returning `tool_reference` blocks from a custom tool’s `tool_result`. In that mode, Anthropic is no longer doing the retrieval step for you; your runtime is. ([Claude][6])

### Sequence diagram

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Anthropic API
    participant M as Claude
    participant R as Client-side tool index/search
    participant T as External tool

    U->>C: Ask for task
    C->>A: messages.create + custom_search tool + deferred catalog
    A->>M: Initial context with search tool only
    M-->>A: tool_use(custom_search, query)
    A-->>C: custom search request
    C->>R: Search local catalog / vector index / regex / BM25
    R-->>C: Matching tool names
    C->>A: tool_result with tool_reference blocks
    A->>M: Expanded discovered tool definitions
    M-->>A: tool_use(discovered tool)
    A-->>C: tool_use block
    C->>T: Execute discovered tool
    T-->>C: Result
    C->>A: tool_result
    A->>M: Continue
    M-->>A: Final answer
    A-->>C: Response
```

---

# The agent-framework internals that are worth teaching explicitly

If you want students to understand what is really going on inside “agent frameworks,” I would make these four hidden subsystems explicit.

## 1) State store

Anthropic Agent SDK sessions accumulate context across turns, and LangGraph persists graph state as checkpoints. This is the layer that makes agents feel continuous. It is not model magic. ([Claude][2])

## 2) Orchestration loop

Anthropic’s SDK says one turn is: Claude responds, SDK executes tools, results feed back, repeat. LangChain says `create_agent` is a graph runtime with a model node, tools node, and middleware, built on LangGraph. ([Claude][2])

## 3) Policy/control plane

Hooks and middleware live outside the model. Anthropic hooks can intercept `PreToolUse` and `PostToolUse`, and Anthropic says they run in your application process rather than inside the context window. LangChain middleware can update context and redirect lifecycle flow. ([Claude][2])

## 4) Context-engineering layer

LangChain’s docs say context engineering controls what goes into each model call: instructions, tools, messages, model choice, and output format. Anthropic’s docs say tool search, programmatic tool calling, prompt caching, and context editing each reduce a different source of context growth. ([LangChain Docs][7])

---

# The teaching punchline

If I had to compress the whole lecture into one paragraph, I would say this:

> An LLM agent is not “the model doing actions.” It is a **runtime loop** around the model. The model receives context, emits text or a structured tool request, an external runtime executes that request, and the result is fed back into the next turn. SDKs hide this loop, frameworks formalize it, server tools move execution into the provider runtime, and tool search moves large tool catalogs into a retrieval layer. But none of those layers change the core fact that execution is outside the model and continuity depends on context/state management. ([Claude][1])

If you want, I’ll turn this into a **teaching-ready handout** with one page per generation and cleaner presentation diagrams.

[1]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works "How tool use works - Claude API Docs"
[2]: https://platform.claude.com/docs/en/agent-sdk/agent-loop "How the agent loop works - Claude API Docs"
[3]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use "Define tools - Claude API Docs"
[4]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner "Tool Runner (SDK) - Claude API Docs"
[5]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/server-tools "Server tools - Claude API Docs"
[6]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool "Tool search tool - Claude API Docs"
[7]: https://docs.langchain.com/oss/python/langchain/context-engineering "Context engineering in agents - Docs by LangChain"
