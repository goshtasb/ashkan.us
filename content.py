# All text on the site. [[page]] becomes the right link for each build.
GH='https://github.com/goshtasb/'
LINKEDIN='https://www.linkedin.com/in/ashkangoshtasb/'
X='https://www.x.com/Ashkon'

PROJECTS=[
 dict(id='opencouncil',name='OpenCouncil',kind='Open source / AI research',
  text='Hand it an idea. Claude, Gemini and Grok each search the web on their own for who is doing it now and who tried it and failed. Then one of them merges the briefs into a verdict. Open source (MIT).',
  story=True,links=[('View on GitHub',GH+'OpenCouncil')]),
 dict(id='biditbot',name='BidItBot',kind='Product / Home renovation estimates',
  text='A home renovation estimation engine. It instantly quotes homeowners, weeds out tire-kickers, and flags risks.',
  story=True,links=[('Visit website','https://biditbot.com/')]),
 dict(id='anie',name='ANIE',kind='Open source / News analysis',
  text='The Acuity Narrative Integrity Engine: a forensic analysis engine that sits in your browser (and mobile share sheet). It doesn’t just read the text; it x-rays the narrative structure.',
  story=True,links=[('Visit website','https://www.goanie.com/'),('View on GitHub',GH+'Anie')]),
 dict(id='omniglass',name='OmniGlass',kind='Open source / Desktop AI',
  text='Snip part of your screen and get buttons that do something about it. Snip a Python error and run the fix. Snip a table and save the CSV. It can run on a local model, fully offline. Open source (MIT).',
  links=[('View on GitHub',GH+'OmniGlass')]),
 dict(id='nars-jarvis',name='NARS-JARVIS',kind='Open source / Mac assistant',
  text='An assistant that lives on your Mac. A local language model does the talking, and a small reasoning engine remembers what it learns. It asks before it does anything risky. Open source (MIT).',
  links=[('View on GitHub',GH+'NARS-JARVIS')]),
 dict(id='eagle-eye',name='Project Eagle Eye',kind='Open source / Wi-Fi sensing',
  text='Wi-Fi as a sensor: is someone in the room, are they moving, and how fast are they breathing. The demo runs on simulated people, and the version for real hardware hasn’t met a physical board yet. Open source (MIT).',
  links=[('View on GitHub',GH+'project-eagle-eye')]),
 dict(id='vooj',name='VOOJ',kind='Service / On-demand beauty',
  text='On-demand beauty services.',
  video=('https://player.vimeo.com/video/808460754?h=3feadbb4cf&autoplay=1&title=0&portrait=0&byline=0','https://vimeo.com/808460754/3feadbb4cf','VOOJ intro video')),
 dict(id='musickong',name='MusicKong',kind='Search engine / Music prices',
  text='The internet’s first music search and price comparison engine.',
  video=('https://www.youtube-nocookie.com/embed/2ZT9uqKEeyI?rel=0&autoplay=1','https://www.youtube.com/watch?v=2ZT9uqKEeyI','MusicKong tutorial video')),
]

ABOUT=[
 ('Background','I enjoy finding solutions to everyday problems and I like building software, mostly to cure my own headaches. If they happen to cure yours too, you’re welcome, and I’m taking full credit.'),
 ('Hobbies','I’ve been playing tennis for years and spend an unreasonable amount of my free time on the court. If you’re in the LA area and ever want to rally, let me know. I’m always looking for an excuse to play.'),
 ('Favorite things','Lately, I’ve been deep down the AI and robotics rabbit hole. I’ve always been a massive computer nerd, and trying to figure out exactly what these machines are capable of next is pretty much my favorite puzzle.'),
]

T1='''<div class="scroll"><table><thead><tr><td></td><th scope="col">Council</th><th scope="col">One Claude agent</th></tr></thead><tbody>
<tr><th scope="row">Core known issues found</th><td>14/24 (58%)</td><td>22/30 (73%)</td></tr>
<tr><th scope="row">Median time per review</th><td>17.0 min</td><td>1.3 min</td></tr></tbody></table></div>'''
T2='''<div class="scroll"><table><thead><tr><td></td><th scope="col">Council</th><th scope="col">One Claude agent</th></tr></thead><tbody>
<tr><th scope="row">Passed every hidden test (scored runs)</th><td>6/11</td><td>16/20</td></tr>
<tr><th scope="row">Same, counting the 3 council crashes as misses</th><td>6/14</td><td>16/20</td></tr>
<tr><th scope="row">Median time</th><td>67.8 min</td><td>1.1 min</td></tr></tbody></table></div>'''
def P(*a): return ''.join(x if x.startswith('<') and not x.startswith('<strong') else f'<p>{x}</p>' for x in a)

POSTS=[
dict(id='opencouncil',date='December 16, 2026',by='By Ashkan Goshtasb · December 16, 2026',
 seo='OpenCouncil: My Multi-Agent AI Council Lost at Code',
 title='I Built an AI Council to Write Code. It Lost. So Now It’s a Side Project.',
 deck='How OpenCouncil went from three models debating pull requests to a side project where three models research whether an idea is worth building.',
 body=[
 ('What it started as',P('I built OpenCouncil as a coding tool. The first commit landed on September 17, 2026, and the first public release followed the next day as Open Councilmen. Version 0.2.0 renamed it Open Council on October 14.',
  'A lot of bad agent code isn’t badly written. It’s the right code for the wrong plan. So I put the effort before the code. Three AI seats, each from a different lab, argued over a plan until they all signed off on the same document:',
  '<ul><li><strong>Lead PM</strong> (Gemini, through Antigravity) wrote the plan.</li><li><strong>Chief Engineer</strong> (Claude Code) objected to it, and built it once I approved.</li><li><strong>Chief Architect</strong> (Grok) broke ties and did the standards sign-off.</li></ul>',
  'Nothing got written until I approved the signed document. Then the Engineer built it in an isolated clone, and the harness ran the project’s tests before anything was pushed. If a gate failed, the run ended as blocked, not done.',
  'The bet was that models from different labs think differently, so together they should catch what one misses. I tested it.')),
 ('What the tests showed',P('In November I ran two head-to-head benchmarks against one Claude agent working alone, with the tasks, scoring and analysis fixed in the repo before any run counted. The council lost both.',
  '<strong>Code review.</strong> 10 real pull requests from Martian’s open code-review benchmark, each with known issues.',T1,
  'The council’s reviews were about nine times longer, but fewer of the problems it raised were real: 13% against 21%. It found no known issue more often than the single agent. Only 18 runs were judged, and the difference is not statistically significant (sign test p = 0.125). The council didn’t win.',
  '<strong>Full loop.</strong> 5 small repos with hidden acceptance tests, each with a trap that needed reading files the task didn’t mention.',T2,
  'Usage limits cut the planned 15 council runs and 50 single-agent runs short. The single agent had no crashes.',
  'The detail that stuck with me: the council’s code failed 7 hidden tests, and its own final plan had named all 7. It saw the risk, then deferred it, ruled it out of scope, or got it wrong.',
  'There were caveats. The Gemini model I pre-registered for the Lead PM seat ran out of quota, and most council runs used a smaller Gemini instead. The review runs were scored by a Claude judge because the planned Gemini cross-check judge didn’t answer. The council also cost more: $6.44 per full-loop run against $0.34 for the single agent, counting Claude calls only at API prices.',
  'So I stopped using it for code.')),
 ('The in-between step: polish',P('The first thing I changed was the debate. In late November I added council polish: Claude, Gemini and Grok each critique a text alone, and one model merges the anonymous critiques into a stronger draft. No tools, no vote, no debate rounds.',
  'My December 5 dev.to post described polish as a way to pressure-test ideas. But polish doesn’t check facts and doesn’t give a verdict. The go or no-go was still mine.',
  'I tested it too. In the owner’s round 2, over 60 scored runs, the council found 84.3% of the seeded flaws in specs against 81.3% for one Claude Opus 5.5 call. The gap was +3.0 points with a 95% interval of -1.8 to 7.5, which includes zero. Those numbers come from my own report of the run and weren’t recomputed in the repo. Again, not a win.')),
 ('Where it is now',P('Since December 7 I’ve used OpenCouncil to research ideas, mostly as a side project I enjoy playing with. The command for that is council vet. I’m not using it to find flaws in specs.',
  'You give vet an idea. Claude, Gemini and Grok each search the live web separately, looking for who is doing this now, who tried it before and failed, and why. Then one seat, Claude by default, merges the three briefs into one verdict: <strong>go</strong>, <strong>no-go</strong>, or <strong>conditional</strong>. There’s no vote.',
  'The verdict rule is written down. An idea in a crowded space, where others already do the same thing, is a no-go, unless the idea itself adds a differentiator. Then it’s conditional, and the verdict lists the change. A go means the idea is sound to build as specified.',
  'The seats can search the web but can’t read local files or write anything. Every brief and the raw output of every call are saved, so I can check what each seat found. If a seat fails, the run stops and names it instead of quietly producing a verdict from the seats that answered.',
  'Much of the work since has gone into making vet usable by other people. Version 0.5.0 on npm (December 15) includes vet, polish and setup, with a one-line installer, and vet runs on Windows without WSL. A newer one-key mode runs all three seats through one OpenRouter key, and a browser page uses it. The repo is clear that one-key mode hasn’t been shown to match the three-app results.',
  'The code council is still in the tool, so the November runs can be repeated. It’s no longer the recommended use.')),
 ('How the idea test went',P('I pre-registered an idea-approval benchmark before any run: council vet against one Claude Opus 5.5 call on twelve ideas, scored on false approvals and on naming companies that tried the idea and failed. The first run, on December 7, is marked invalid because the Gemini and Grok seats didn’t answer. It isn’t a result.',
  'So far, no published test shows vet picking ideas better than one good model. I don’t lean on its verdict. I like seeing what three separate researchers dig up, and I still make the call myself.')),
 ('A takeaway for anyone building multi-agent tools',P('Test a council against one good model, with the tasks, scoring and pass rules fixed before any run counts. Then look at how it fails, not just whether it fails. My council wasn’t missing the problems. It was naming them and then setting them aside to reach agreement. That told me the debate was the wrong shape for code, where a test decides who is right. Match the structure to the job, and be willing to change what the tool is for when the numbers say so.',
  'For me, that ended up being a fun side project rather than a better way to write code.',
  'The code, the benchmark pre-registrations and the November run files are at <a href="https://github.com/goshtasb/OpenCouncil">github.com/goshtasb/OpenCouncil</a>.')),
 ]),
dict(id='biditbot',date='Spring 2026',by='By Ashkan Goshtasb · Looking back at February to May 2026 · Written December 2026',
 seo='How BidItBot Started in 2026: A Look Back',
 title='How BidItBot Started, Spring 2026',
 deck='Looking back at an estimating tool that began under another name and became BidItBot in May 2026.',
 body=[
 ('Why I’m writing this now',P('This is a look back, written in December 2026, at how BidItBot started. I rebuilt the timeline from the commit history of its code and from the public site. The dates below come from those records.')),
 ('It started as SnapEstimate',P('The first commit is dated February 25, 2026, and reads “SnapEstimate V1 MVP — Phases 1 &amp; 2 complete.” The same day came branded links, a two-step lead gate and contractor email alerts.',
  'That evening, a commit replaced a five-screen form with a conversational chat interface. On March 3, the photo upload step came out of the chat flow. On March 6, I added a contractor portal.',
  'A commit on March 11 is titled “Go-Live: CORS, Test Bot sandbox, and telemetry Ghost Mode.” On March 13, an Integration tab added three website embed options and a floating widget script. On March 18, the widget was allowed to be embedded on third-party sites such as Wix.')),
 ('Real prices instead of placeholders',P('On March 14, the code got Craftsman 2026 regional cost modifiers and a pipeline from zip code to region. On March 16, a commit replaced all 63 placeholder assembly prices with Craftsman 2026 data, and another updated the estimate disclaimer to mention the minimum service call fee. A commit that day says it plainly: “Craftsman data is the authority.”',
  'Today the site says every number is calculated against 2026 Craftsman pricing, “never invented or guessed,” and that the engine applies the contractor’s per-trade and per-zip multipliers and enforces a minimum service fee on every quote.')),
 ('Knowing when not to quote',P('A chat prompt change on March 4 treated exterior painting as a site-visit job. In April, the list grew: an expanded site-visit list for structural projects on April 2, and flags for wood rot, termite damage and water damage on April 16.',
  'The site now describes this as knowing its limits: “Hazards, structural work, and jobs that need an inspection are flagged for a site visit — the AI does not bluff.” The FAQ adds that when the engine detects out-of-scope work, it routes the homeowner to a “schedule a site visit” flow instead of guessing at a price range.')),
 ('The rename',P('The domain biditbot.com was registered on May 19, 2026, at 10:07 PM PT. On May 20, a commit started the rebrand with a redirect from the old domain, and the next one made the cutover: “drop snapestimate.net, biditbot.com only.” Later that day, a brand sweep replaced all SnapEstimate display text with BidItBot. On June 24, a 301 redirect from snapestimate.net to biditbot.com completed the cutover.',
  'The site’s own pages carry “EST. 2026.”')),
 ('What it does now',P('BidItBot is an estimate chat that sits on a contractor’s website or is shared as a link. The homeowner describes the job in plain language and gives a zip code, the AI asks clarifying questions, and it matches the work to the Craftsman catalog and returns an itemized range. The contractor gets the job description, the itemized estimate and the homeowner’s reaction to the price in a lead inbox.',
  'My site describes it as a “Home Renovation Estimation Engine: BidItBot instantly quotes homeowners, weeds out tire-kickers, and flags risks.” The BidItBot FAQ is narrower about scope: it is built for small, remote-quotable handyman work such as repairs, maintenance and punch-list items, not full remodels or additions.',
  'The site is at <a href="https://biditbot.com/">biditbot.com</a>.')),
 ]),
dict(id='anie',date='December 2025',by='By Ashkan Goshtasb · Looking back at December 2025 · Written December 2026',
 seo='How ANIE Started in December 2025: A Look Back',
 title='How ANIE Started, December 2025',
 deck='Looking back at the first two weeks of a browser tool that scores how a news article is built, not just what it says.',
 body=[
 ('Why I’m writing this now',P('This is a look back, written in December 2026, at work I did in December 2025. I rebuilt the timeline from the commit history of the public ANIE repo, so the dates below are the dates of commits, not memories.')),
 ('The first commit',P('The first commit landed on December 4, 2025, at 10:35 AM PT. It was titled “Initial commit: Aegis A.N.I. (Aggregate Narrative Integrity) Engine.” It already had most of the shape the project kept:',
  '<ul><li>A FastAPI backend that used xAI’s Grok-3 to analyze articles.</li><li>A Chrome extension MVP for scanning web pages.</li><li>A four-part forensic analysis: Authority, Emotion, Logic and Headline.</li><li>A guest-mode credit system, with Supabase for caching and credits.</li></ul>',
  'That same day I added caching and a Render deploy config, connected the extension to the live API, and added an evidence locker, a marketing site and in-page highlighting of the flagged passages. By the evening there were fixes for false positives on stock ticker widgets and earnings reports. That turned into a theme.')),
 ('A new name every couple of days',P('The name moved around. At 1:10 PM PT on December 4, a commit renamed the extension to Anie, short for Aegis Narrative Integrity Engine. On December 6, another commit rebranded it to Acuity: “The System is ACUITY, the Interface is A.N.I.E.” The repo is still titled “Project Aegis / A.N.I.E. (Acuity Narrative Integrity Engine).”')),
 ('Getting past the page',P('On December 5 I added mobile and web support with server-side scraping, so a scan didn’t have to start inside the extension. Paywalled sites were a problem, so I added an archive fallback. Later that day came the Anie Mobile App, built with React Native and Expo, with a share extension so an article could be scanned straight from Safari or another app’s share sheet.',
  'The domain goanie.com was registered on December 6, 2025. On December 9, a commit pointed all the site URLs at <a href="https://www.goanie.com/">www.goanie.com</a>. On December 10, the site’s Chrome extension links were updated to the actual Chrome Web Store listing.')),
 ('The false positives',P('Much of the first week went into articles the engine scored wrong. Earnings reports and financial news kept getting flagged, and the fixes stacked up: V3.2 “Temporal Verification,” V3.3 “Mandatory Freshness Override,” V3.4 financial content detection. On December 6 came content-type awareness to tell marketing apart from manipulation, then exceptions for geopolitical and lifestyle pieces.',
  'On December 7, V4.0 introduced the 4-vector forensic analysis. The same day brought Interrogation Mode, which lets you ask follow-up questions about a scan. On December 8 I added thumbs up and down feedback on results.')),
 ('What it is now',P('The README describes ANIE as an open-source forensic analysis platform that detects manipulation, bias and psychological operations in news articles and web content. Given a URL or text, it returns a 0 to 100 Narrative Integrity Score, broken down across four vectors: Reality Anchoring, Tribal Engineering, Neuro-Linguistic Intent and Logical Integrity. It runs as a Chrome extension, a website, and a mobile app with a native share-sheet extension.',
  'On my site I describe it this way: “a forensic analysis engine that sits in your browser (and mobile share sheet). It doesn’t just read the text; it x-rays the narrative structure.”',
  'The repo got a README and an MIT license for its open-source release on April 20, 2026, and was tagged v1.0.0 that day. In November 2026, the scoring of the forensic checklist moved into code, based on majority-voted answers from several model runs, so the same answers give the same score.',
  'The code is at <a href="https://github.com/goshtasb/Anie">github.com/goshtasb/Anie</a>.')),
 ]),
]
