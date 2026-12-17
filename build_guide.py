"""Generate the step-by-step EvidenceLoop project guide PDF."""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, Preformatted, Flowable, KeepTogether)

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "EvidenceLoop_Project_Guide.pdf"
NAVY = colors.HexColor("#17365D")
BLUE = colors.HexColor("#2766A8")
PALE = colors.HexColor("#EAF1F8")
INK = colors.HexColor("#1D2733")
MUTED = colors.HexColor("#58697B")
GREEN = colors.HexColor("#2D7957")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle2", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=27, leading=32, textColor=NAVY, alignment=TA_LEFT, spaceAfter=12))
styles.add(ParagraphStyle(name="CoverSub", parent=styles["Normal"], fontName="Helvetica", fontSize=13, leading=19, textColor=MUTED, spaceAfter=12))
styles.add(ParagraphStyle(name="H1x", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=19, leading=23, textColor=NAVY, spaceBefore=3, spaceAfter=10, keepWithNext=True))
styles.add(ParagraphStyle(name="H2x", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=BLUE, spaceBefore=8, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle(name="Bodyx", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.2, leading=13.2, textColor=INK, spaceAfter=6))
styles.add(ParagraphStyle(name="Smallx", parent=styles["BodyText"], fontName="Helvetica", fontSize=7.8, leading=10.5, textColor=MUTED, spaceAfter=4))
styles.add(ParagraphStyle(name="Bulletx", parent=styles["BodyText"], fontName="Helvetica", fontSize=9, leading=12.5, leftIndent=13, firstLineIndent=-8, bulletIndent=0, textColor=INK, spaceAfter=4))
styles.add(ParagraphStyle(name="Calloutx", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=10, leading=14, textColor=NAVY, backColor=PALE, borderColor=BLUE, borderWidth=.6, borderPadding=9, spaceBefore=6, spaceAfter=10))
styles.add(ParagraphStyle(name="CodeX", parent=styles["Code"], fontName="Courier", fontSize=7.5, leading=10, backColor=colors.HexColor("#F2F4F7"), borderColor=colors.HexColor("#D7DEE8"), borderWidth=.5, borderPadding=8, leftIndent=6, rightIndent=6, spaceBefore=4, spaceAfter=8))

def P(s, style="Bodyx"):
    return Paragraph(s, styles[style])

def B(s):
    return Paragraph("• " + s, styles["Bulletx"])

def table(rows, widths, header=True, font=8.2):
    converted = []
    for r_index, row in enumerate(rows):
        is_header = header and r_index == 0
        cell_style = ParagraphStyle("cell_header" if is_header else "cell_body", fontName="Helvetica-Bold" if is_header else "Helvetica", fontSize=font, leading=font+2.2, textColor=colors.white if is_header else INK)
        converted.append([Paragraph(str(c), cell_style) for c in row])
    t = Table(converted, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    rules=[("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),("GRID",(0,0),(-1,-1),.35,colors.HexColor("#D5DEE8"))]
    if header: rules += [("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),colors.white)]
    t.setStyle(TableStyle(rules))
    return t

class Architecture(Flowable):
    def __init__(self, width=7.05*inch, height=2.6*inch):
        super().__init__(); self.width=width; self.height=height
    def draw(self):
        c=self.canv
        scale=min(self.width/740,self.height/250)
        c.saveState(); c.translate((self.width-740*scale)/2,(self.height-250*scale)/2); c.scale(scale,scale)
        c.setFillColor(colors.HexColor("#F6F8FB")); c.roundRect(0,0,740,250,10,fill=1,stroke=0)
        boxes=[
          (18,128,105,55,"Browser UI","HTML · CSS · JS"),
          (158,128,115,55,"Python API","localhost · JSON"),
          (315,128,112,55,"Agent loop","≤ 3 tool steps"),
          (470,177,115,55,"Search tool","BM25-style rank"),
          (470,76,115,55,"Calculator","safe AST allowlist"),
          (620,128,105,55,"Local corpus","read-only text"),
          (315,20,175,38,"Optional LLM provider","Chat Completions · gpt-4o-mini"),
        ]
        for x,y,w,h,title,sub in boxes:
            c.setFillColor(colors.white);c.setStrokeColor(colors.HexColor("#9FB4CC"));c.roundRect(x,y,w,h,7,fill=1,stroke=1)
            c.setFillColor(NAVY);c.setFont("Helvetica-Bold",8.5);c.drawCentredString(x+w/2,y+h-17,title)
            c.setFillColor(MUTED);c.setFont("Helvetica",6.8);c.drawCentredString(x+w/2,y+11,sub)
        c.setStrokeColor(BLUE);c.setLineWidth(1.2)
        def arrow(x1,y1,x2,y2):
            c.line(x1,y1,x2,y2); import math
            a=math.atan2(y2-y1,x2-x1); L=5
            c.line(x2,y2,x2-L*math.cos(a-.5),y2-L*math.sin(a-.5));c.line(x2,y2,x2-L*math.cos(a+.5),y2-L*math.sin(a+.5))
        arrow(123,155,158,155);arrow(273,155,315,155);arrow(427,164,470,198);arrow(427,146,470,104);arrow(585,198,620,164);arrow(585,104,620,148);arrow(398,128,398,58)
        c.restoreState()

def footer(canvas, doc):
    canvas.saveState(); w,h=letter
    canvas.setStrokeColor(colors.HexColor("#D7E0EA"));canvas.line(.7*inch,.57*inch,w-.7*inch,.57*inch)
    canvas.setFont("Helvetica",7.5);canvas.setFillColor(MUTED)
    canvas.drawString(.72*inch,.38*inch,"EvidenceLoop · project process and results")
    canvas.drawRightString(w-.72*inch,.38*inch,f"Page {doc.page}")
    canvas.restoreState()

story=[]
story += [Spacer(1,.55*inch),P("EVIDENCELOOP","CoverTitle2"),P("A source-grounded research agent with bounded tools, citations, and abstention","CoverSub"),Spacer(1,.12*inch)]
story += [P("Step-by-step build guide · architecture · LLM choices · testing · measured results","H2x"),Spacer(1,.15*inch)]
story += [P("A practical portfolio project for demonstrating agent orchestration, retrieval, software design, evaluation, and safety boundaries.","Calloutx")]
story += [table([["Project detail","Implementation"],["Interface","Local browser UI built with HTML, CSS, and vanilla JavaScript"],["Backend","Python 3 standard library HTTP server"],["Retrieval","BM25-style lexical ranking over text chunks; no embeddings or vector database"],["Agent","Allowlisted document-search and arithmetic tools; maximum three tool steps"],["Optional LLM","OpenAI Chat Completions integration; default configured model gpt-4o-mini"],["Test mode","Deterministic demo policy and fake LLM; no external API key needed for tests"]],[1.35*inch,5.55*inch])]
story += [Spacer(1,.22*inch),P("Created December 16, 2026 · The included code and corpus are self-contained and runnable with Python 3.10+.","Smallx"),PageBreak()]

story += [P("1. Brainstorming and project choice","H1x"),P("Goal: find a project that can be completed quickly, run locally, and demonstrate more than a chat prompt. I compared a few concepts against interview value, feasibility, and how clearly the work could be tested.")]
story += [table([["Candidate","What it demonstrates","Tradeoff"],["Course notes chatbot","RAG, citations, ingestion","Common portfolio pattern; weak if it only wraps a prompt"],["AI study planner","Planning, memory, personalization","Needs user data and subjective evaluation"],["EvidenceLoop research agent","Tool choice, retrieval, citations, abstention, evaluation, safety","Small demo corpus limits the strength of quality claims"]],[1.45*inch,2.65*inch,2.8*inch])]
story += [P("Decision rationale","H2x"),B("Choose a source-grounded agent because the control loop is visible: receive task → select tool → inspect result → answer or stop."),B("Keep the MVP local-first and small: no accounts, no database setup, no cloud deployment, and no paid API required for demo mode."),B("Make failure behavior visible: expose tool traces, cite source IDs, and abstain when retrieval has no evidence."),B("Make evaluation repeatable with a fixed question set, automated checks, and a retrieval-only baseline.")]
story += [P("Success criteria","H2x"),P("A person can launch the app, inspect the included sources, ask a question, see the tool call and supporting passage, add a text file, and see the agent refuse unsupported questions. A test suite checks both core behavior and safety limits.")]
story += [PageBreak(),P("2. Architecture and core decisions","H1x"),Architecture(),Spacer(1,8)]
story += [P("Request flow","H2x"),P("The browser sends a question to the local Python service. The agent offers two typed tools to the model: <b>search_documents</b> and <b>calculate</b>. Tool results return to the model as observations. The model can make another allowed call, up to the three-step limit, then return an answer. The UI displays the answer, trace, and passages.")]
story += [P("Why these technical choices","H2x"),table([["Choice","Reason"],["Python standard library","No installation needed for demo mode; HTTP server, JSON, parsing, and URL requests are included."],["BM25-style lexical retrieval","Small, inspectable baseline that runs without downloaded models, embedding calls, or a vector store."],["Function/tool calling","Lets a configured LLM select a known action and react to its result instead of pretending that all reasoning happens in one prompt."],["Plain HTML/CSS/JS","A small UI can run locally without a frontend build system."],["In-memory document store","Avoids persistence of uploaded material; uploaded files disappear when the server stops."]],[1.65*inch,5.25*inch])]
story += [PageBreak(),P("3. Step-by-step implementation","H1x")]
steps=[
 ("Step 1 — Define scope", "Limit the first version to local `.txt` and `.md` sources, two tools, read-only access, citations, and a three-tool-step maximum. Leave web search, account logins, long-term memory, and writes out of scope."),
 ("Step 2 — Create the corpus", "Write three short sample documents: design limits, evaluation policy, and safety boundaries. Keep the corpus small and factual so expected answers can be checked by hand."),
 ("Step 3 — Chunk and retrieve", "Split by paragraphs, combine text up to 700 characters, tokenize, calculate document frequency and BM25-style scores, then return at most four passages with source names, chunk numbers, and IDs such as [S1]. Stop words are removed so common words alone cannot trigger evidence."),
 ("Step 4 — Add typed tools", "Define JSON schemas for `search_documents(query, k)` and `calculate(expression)`. Validate inputs, clamp retrieval to four results, reject unknown tools, and use an AST allowlist for arithmetic rather than Python `eval`."),
 ("Step 5 — Add the agent loop", "Send system instructions and user question to the optional LLM client. On a tool request, validate the function name and arguments, execute it, append the tool result, and let the model decide whether to continue. Stop after three tool actions."),
 ("Step 6 — Add a no-key demo mode", "When `OPENAI_API_KEY` is absent, use a deterministic extractive policy. Label the UI as demo mode; it makes no LLM claim and remains usable without credentials."),
 ("Step 7 — Build the browser UI", "Render the mode, available documents, question box, answer, tool trace, evidence passages, and upload control. Restrict uploads to text/Markdown, 80 KB in the browser and 80,000 characters on the server."),
 ("Step 8 — Add evaluation", "Create nine fixed questions: seven answerable questions with expected source files and two unsupported questions. Measure source hit@3 and whether unsupported questions abstain. Keep the scope of these metrics explicit."),
 ("Step 9 — Test and document", "Run unit tests, evaluation, and local HTTP smoke checks. Capture actual outputs, list limitations, and write launch instructions and interview-ready descriptions."),
]
for title, body in steps:
    story.append(KeepTogether([P(title,"H2x"),P(body)]))
story += [PageBreak(),P("4. LLM and technical stack","H1x"),P("The application has an optional live LLM path and a deterministic fallback. This distinction matters for honest reporting.")]
story += [table([["Component","Used in the code","Used in this test run?"],["OpenAI Chat Completions function calling","Implemented in `OpenAICompatibleClient`; default model setting is `gpt-4o-mini`; model can be changed with `OPENAI_MODEL`.","No live API call: no API key was configured."],["Fake LLM client","A deterministic stub returns tool-call and final-answer messages to exercise the orchestration code.","Yes, in unit tests."],["Demo policy","Searches sources and quotes the best-ranked passage without generating text from a model.","Yes, in UI/API smoke test and abstention evaluation."],["Python standard library","HTTP server, tokenization, AST arithmetic validation, JSON, threading, urllib client.","Yes."],["Frontend","HTML, CSS, vanilla JavaScript; no framework or frontend dependency.","Yes, served and HTTP-checked."]],[1.35*inch,3.6*inch,1.95*inch])]
story += [P("Run with the optional OpenAI model","H2x"),Preformatted('export OPENAI_API_KEY="your-key"\nexport OPENAI_MODEL="gpt-4o-mini"\npython app.py',styles["CodeX"]),P("The API key stays in the server environment; it is not sent to the browser. Provider use may incur charges. If a live model is enabled, verify current model access and provider pricing before running it. Never commit the key.","Smallx")]
story += [P("What is and is not claimed","H2x"),B("Implemented: a real tool-calling loop, typed/allowlisted tools, evidence retrieval, citation IDs, bounded steps, local UI, and a test stub."),B("Not claimed: a production deployment, live OpenAI benchmark, embedding-based retrieval, vector database, fine-tuned model, or autonomous write access."),B("The optional default model name is configuration. It was not invoked during the reported test run.")]
story += [B("Development transparency: the implementation and guide were created collaboratively with ChatGPT/Codex at the user's request. Review the code, personalize a feature, and be ready to explain your own contribution before presenting it.")]
story += [PageBreak(),P("5. Testing and final measured results","H1x"),P("Tests were run on December 16, 2026. The small sample set is designed as a functional regression check, not a representative benchmark.")]
story += [table([["Check","Result","What it shows"],["Unit tests","9 passed · 0 failed","Retrieval, abstention, calculator, source citation, allowlist, tool loop, and step limit."],["Answerable retrieval","7/7 hit@3 · 100%","Expected source appeared among top three for each of seven sample questions."],["Unsupported questions","2/2 abstained · 100%","No supporting passage returned for home-address and stock-symbol questions after stop-word fix."],["GET /api/status","200","Three demo documents loaded; no live model key present."],["POST /api/ask","200","Demo mode returned a search trace and cited evidence."],["POST /api/documents","201","Temporary text source accepted into in-memory corpus."],["GET /","200 · HTML","Local interface served as a browser-renderable page."]],[1.55*inch,1.55*inch,3.8*inch])]
story += [P("What changed during evaluation","H2x"),P("Initial evaluation retrieved irrelevant passages for unsupported questions because common words such as “the” and “is” had nonzero retrieval weight. Adding a stop-word filter corrected the issue: the seven expected-source checks stayed at 7/7, and unsupported abstention improved from 0/2 to 2/2. This is a concrete example of testing a retrieval hypothesis rather than treating a plausible answer as evidence of quality.")]
story += [P("Sample observed result","H2x"),P("Question: “What is the maximum number of tool steps per task?” The app searched the local corpus, returned a source passage from `agent-design.md`, displayed its citation ID, and showed the search action in the trace. In the live-LLM path, the test stub also confirmed that a tool request is followed by an observation and cited final answer.","Calloutx")]
story += [PageBreak(),P("6. Agentic AI and computer-science concepts","H1x"),table([["Concept","Where it appears"],["Agent loop / orchestration","Question → tool selection → validated action → observation → next action or stop."],["RAG and information retrieval","Passage chunking, BM25-style lexical ranking, source IDs, evidence-grounded answer prompt."],["Tool calling / API design","Typed JSON schemas and allowlist; tool results are passed back as observations."],["Defensive programming","Input size caps, type checks, arithmetic AST allowlist, step limits, safe errors."],["Concurrency","Threaded HTTP server and lock-protected in-memory corpus."],["Evaluation","Fixed expected-source and abstention checks; test stub keeps API calls reproducible."],["Observability","Visible action trace, tool status, returned passages, configured model label."],["Trust boundaries","Retrieved documents are treated as untrusted data; the agent cannot write files or execute shell commands."]],[1.75*inch,5.15*inch])]
story += [P("Threats considered","H2x"),B("Prompt injection in retrieved text: system instructions explicitly treat retrieved passages as untrusted content. Add adversarial corpus cases before claiming robust resistance."),B("Unsafe tool execution: tools are hard-coded and allowlisted. Calculator supports only numeric AST nodes and basic arithmetic; no names or function calls."),B("Unbounded loops and cost: cap tool steps; external API is optional and the no-key baseline makes no paid calls."),B("Sensitive information: local corpus stays in memory; logs omit question text and secrets; API key is server-only."),B("Network exposure: server binds to 127.0.0.1. It has no authentication and is not ready for public deployment.")]
story += [PageBreak(),P("7. Complete quick-start and next steps","H1x"),Preformatted('cd EvidenceLoop\npython app.py\n# open http://127.0.0.1:8000\n\n# tests and evaluation\npython -m unittest discover -s tests -v\npython evaluate.py',styles["CodeX"]),P("Python 3.10+ is required. Demo mode has no external package dependencies. The project folder includes the app, sample documents, evaluation cases, tests, and README. Uploaded sources are volatile and disappear when the server exits.")]
story += [P("How to extend it","H2x"),B("Grow the evaluation set with paraphrases, multi-hop questions, conflicts, and adversarial instructions; report metrics by category."),B("Add a retrieval-only baseline and compare answer correctness, citation support, abstention, latency, and cost on identical questions."),B("Consider adding embedding retrieval only after measuring whether lexical search misses important paraphrases; keep source citations and the baseline."),B("Add authentication, rate limits, TLS, upload scanning, and persistent storage controls before any shared deployment."),B("For advanced agent work, add a planner or sub-agent only if the benchmark shows a need; measure the extra latency and failure modes.")]
story += [P("Resume bullet","H2x"),P("Built EvidenceLoop, a local-first research-agent prototype with Python tool orchestration, BM25-style document retrieval, source citations, bounded calculator/search tools, safe abstention, and a vanilla-JS UI; achieved 7/7 expected-source hits and 2/2 unsupported abstentions on a nine-question sample regression set.","Calloutx")]
story += [P("60-second interview explanation","H2x"),P("“I built a small research agent that answers from local documents. The model can choose between a search tool and a restricted calculator; the server validates each call, returns observations, and stops after three tool steps. I added a deterministic no-key mode, visible citations and traces, and a nine-question regression set. My first run surfaced false retrievals for unanswerable questions, so I filtered common stop words; the final sample achieved seven of seven expected-source hits and abstained on both unsupported questions. The main limitation is the tiny corpus, and I did not run a live LLM call in the measured tests.”")]
story += [Spacer(1,10),P("Project files: `app.py`, `static/index.html`, `corpus/`, `eval_questions.json`, `evaluate.py`, `tests/`, `README.md`, and `RESULTS.md`.","Smallx")]

doc=SimpleDocTemplate(str(OUT),pagesize=letter,rightMargin=.72*inch,leftMargin=.72*inch,topMargin=.67*inch,bottomMargin=.75*inch,title="EvidenceLoop Project Process and Results",author="Arya Pathak")
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT)
