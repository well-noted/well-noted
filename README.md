<div align="center">

<a href="https://well-noted.github.io/well-noted-portfolio/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img alt="Thomas E. Tuoti. AI Systems Strategist and Complex Systems Researcher." src="assets/banner-light.svg" width="100%">
  </picture>
</a>

**[Portfolio](https://well-noted.github.io/well-noted-portfolio/)** &nbsp;·&nbsp; **[YouTube @well-noted](https://www.youtube.com/@well-noted)** &nbsp;·&nbsp; **[CoMSES Model Library](https://www.comses.net/users/5554/#code)**

</div>

I build tools that let people and AI agents work on the same body of knowledge, and I set the checks that keep the output honest. Most of it is open source: a TiddlyWiki plugin that connects language models to a wiki, a NetLogo-compatible modeling environment written in Rust, agent-based models of real places, and an editorial rubric for deciding whether AI-generated work is good enough to share.

The [portfolio](https://well-noted.github.io/well-noted-portfolio/) is itself a TiddlyWiki: one HTML file, with each section a view of the same wiki.

## Tools

| | What it is | Status |
| --- | --- | --- |
| **[WikiSage](https://github.com/well-noted/WikiSage)** | AI companion plugin for TiddlyWiki. Chat with OpenAI, Anthropic, Gemini, or a local model, and let it search, read, and edit tiddlers with tools. The agent has no delete tool and its edits can be undone. | Open source, MIT |
| **[Logos](https://github.com/well-noted/Logos)** | Desktop environment for agent-based modeling, written in Rust. It reads and writes NetLogo's `.nlogox` format without loss and runs models on NetLogo or on its own engine, which gives the same numbers as NetLogo 7.0.4 for the same seed (24 of 24 conformance models match). | Preview |
| **[PuppetStudio](https://github.com/well-noted/PuppetStudio)** | Captioned, animated clips from recorded conversations. Built for the ASU College of Global Futures project below. | Public alpha, MIT |
| **[BatchWise](https://github.com/well-noted/BatchWise)** | Meal-prep planner for Android with per-person macro balancing, batch cooking, inventory, and shopping lists. An optional self-hosted server lets agents plan and shop through MCP or REST. | In development |
| **[SleepWell](https://github.com/well-noted/SleepWell)** | Ad-free sleep timer for Android. No network access and no analytics. | MIT |
| **NoteStreams** | My package name for all of my TiddlyWiki plugins, and the second brain built around them: a wiki on MultiWikiServer with a structured tiddler taxonomy and an agent interface through MCP. | Personal |

## Research: agent-based models on real places

Each model has a repository with its code, data, and analysis, and a project page. They run in NetLogo 7.0.4 and in Logos. Claims are fixed in advance and reported as they come out, including when they come out the wrong way.

| Model | Place and period | What it found |
| --- | --- | --- |
| **[Dust Bowl](https://github.com/well-noted/dust-bowl-abm)** ([page](https://well-noted.github.io/dust-bowl-abm/)) | 79 farm families in Morton County, Kansas, 1930 to 1940 | Across seven behavior paradigms with 30 matched seeds each, the mean number of families who left by month 120 runs from 2.9 to 16.2, set beside census records. |
| **[Corded Ware](https://github.com/well-noted/corded-ware-abm)** ([page](https://well-noted.github.io/corded-ware-abm/)) | Households, graves, and patrilines in Bohemia, 2900 to 2300 BCE | The R1a-M417 line reaches 90% of the men in all 20 out-migration runs, in 13 takeover runs, and in none under drift. Richer graves for newcomers do not prove a takeover. |
| **[Heatwave Fires](https://github.com/well-noted/heatwave-fires-abm)** ([page](https://well-noted.github.io/heatwave-fires-abm/)) | British Columbia, 1941 and 2021, under swappable real weather | The claim was a burned-area ratio of at least 5. The result was 0.40, and the README says so plainly. |
| **[MASTOC-LLM](https://github.com/well-noted/MASTOC-LLM)** | Commons model where each herder is a language model | Preliminary. A 2,140-run baseline sweep shows four collapse patterns. The hypotheses about thresholds, memory, and communication are proposed, not yet run. |

## How I work

The governance rubric I use on AI-generated work has four standards:

1. **Factual and contextual rigor.** Cross-check outputs against source constraints.
2. **Structural integrity.** Headings, taxonomy, metadata, and accessibility (WCAG) follow the standard.
3. **Institutional tone.** Voice, pacing, and messaging match the brand before deployment.
4. **Upstream iteration.** When an output fails, find out whether the cause was the prompt, the context, or the model, and fix the system, not the symptom.

I applied it to a real analysis and presentation package for the directors of ASU's College of Global Futures: stance scores labeled as not yet validated, keyword-based theme coding labeled as such, claims checked against dated research with unfinished checks marked pending. Nothing from the panel is reproduced publicly.

## Currently

- Taking **Logos** from preview toward a stable release.
- Running and analyzing the **MASTOC-LLM** sweeps.
- Asking whether a wiki can develop new forms of interaction through sustained work between its users and agents, in ways that stay inspectable, revisable, and transferable. [My argument for why TiddlyWiki suits the LLM wiki pattern](https://well-noted.github.io/well-noted-portfolio/#llm-wiki) is on the portfolio.

## Ask me about

TiddlyWiki and LLM wikis · agent-based modeling and NetLogo · MCP and agent interfaces · quality gates for AI-generated content · generative music video workflows

## Elsewhere

Two music videos made with AI tools, and the standards behind them, are on [YouTube](https://www.youtube.com/@well-noted). The models I have released are in the [CoMSES Model Library](https://www.comses.net/users/5554/#code).
