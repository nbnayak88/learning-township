"""Application portfolios. SALES is the list on the sales page. OPS joins the Operations poster's
core stack (without Perplexity) with the recent additions from the sales page, each tool once."""
SALES = [
 ('sales','Sales and outreach',[('Contact Button','Website button that captures new leads'),('Sendpilot','LinkedIn outreach and replies'),('SendFox','Email newsletters and campaigns'),('KingSumo','Giveaways that bring in leads'),('Intellifluence','Finding and working with influencers'),('Linke','Branded short links with click tracking')]),
 ('content','Content and media',[('Vocallab AI','AI voiceovers and captions'),('Livid','Ad-free video hosting with our branding'),('Qolaba','Text, images, video and audio from several AI models'),('Buildfast','Turns Notion pages into a blog'),('Followr','Planning and publishing social posts')]),
 ('events','Events and learner care',[('Webinar','Live webinars, recordings and attendee analytics'),('Support Board','Learner chat and support tickets'),('Produktly','Guided tours that help new learners get started'),('TidyCal','Booking mentoring and consultation calls'),('HeySummit','Online summits and event registrations')]),
 ('ops','Projects and automation',[('NoCodeBackend','Databases and APIs without heavy coding'),('Reclaim AI','Planning time on the calendar'),('Dart','Projects and tasks'),('KPI Karta','KPIs linked to goals on a visual map'),('Siddhify','Automating repetitive tasks with AI'),('AgenticFlow','AI agents that carry out workflows'),('BreezeDoc','Sending and signing agreements online')])]
_p = {n:d for _,_,l in SALES for n,d in l}
def _l(*items): return [(n, d or _p[n]) for n,d in items]
OPS = [
 ('ai','AI and content',_l(('ChatGPT','Writing, analysis and ideas'),('Claude','Long documents, writing and analysis'),('Gemini','Research and work inside Google apps'),('Gamma','Presentations and one-page sites'),('Lovable','Small web apps built with AI'),('Followr',''),('AI agents','Assistants that carry out set tasks'),('Qolaba',''),('Vocallab AI',''),('Livid',''))),
 ('academy','Academy, community and events',_l(('Zenler','Courses and learner access'),('TagMango','Community and program access'),('Zoom','Live sessions and recordings'),('HeySummit',''),('Webinar',''),('Support Board',''),('TidyCal',''))),
 ('know','Knowledge, planning and business records',_l(('Notion','Knowledge base, SOPs and task tracking'),('Excel','Data cleaning and reports'),('Google Sheets','Shared data and live reports'),('Google Workspace','Mail, documents and shared files'),('Microsoft 365','Documents, sheets and presentations'),('Odoo','CRM and business records'),('Dart',''),('Reclaim AI',''),('KPI Karta',''))),
 ('auto','Automation and integrations',_l(('Pabbly','Workflows that connect our apps'),('AgenticFlow',''),('Siddhify',''),('NoCodeBackend',''))),
 ('design','Design and visualization',_l(('Canva','Posts, posters and simple videos'),('Miro','Workshops and process maps'),('Mural','Group workshops'),('FigJam','Quick sketches and flows'),('Lucidchart','Process and architecture diagrams'),('Mermaid','Diagrams written as text'))),
 ('growth','Marketing and growth',_l(('LinkedIn','Publishing and professional network'),('WhatsApp','Learner groups and updates'),('Telegram','Community channels'),('SendFox',''),('KingSumo',''),('Linke',''),('Intellifluence',''),('Contact Button',''),('Sendpilot',''))),
 ('publish','Publishing and digital products',_l(('Designrr','E-books and guides'),('Buildfast',''),('BreezeDoc',''),('Produktly','')))]
_n=[n for _,_,l in OPS for n,_ in l]
assert len(_n)==len(set(_n))==49, len(_n)
assert set(_p)<=set(_n)
