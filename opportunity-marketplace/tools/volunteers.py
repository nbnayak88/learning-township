"""Volunteer options. All unpaid. Certificate of completion once the agreed activity is finished.
Several come from the volunteering themes in the academy's own Notion 'Education' pages.
(slug, name, theme, time, for, what, you_do[3], done)   for: 'i' newcomers, 'f' experienced, 'b' both"""
THEMES = [('teach','Teach and guide'),('community','Community and events'),('create','Create and publish'),('impact','Social impact and access'),('build','Build and research')]
TIMES = {'once':'One-time','weekly':'A little each week','project':'Short project'}
V = [
 ('mentor','Career mentor','teach','weekly','f','Meet a learner regularly and help them take the next step.',['Agree goals and a rhythm','Share experience, not orders','Close with a short review'],'The agreed set of sessions'),
 ('mock-interviewer','Mock interview partner','teach','once','f','Give someone a realistic practice interview and useful feedback.',['Prepare questions for the role','Hold the interview','Write three clear suggestions'],'The agreed number of interviews'),
 ('guest-speaker','Guest speaker','teach','once','f','Share one lesson from your work in a live session.',['Choose one honest story','Prepare a short talk','Answer questions'],'One delivered session'),
 ('study-circle','Study circle host','teach','weekly','b','Keep a small group learning together.',['Set the weekly topic','Make room for quiet voices','Share a short summary'],'One complete circle'),
 ('english-practice','English practice partner','teach','weekly','b','Help adult learners speak with more confidence.',['Hold relaxed conversations','Correct gently','Suggest one thing to practice'],'The agreed set of conversations'),
 ('career-stories','Know-a-career storyteller','teach','once','f','Explain what your job is really like, for people who have never met someone who does it.',['Describe a normal day','Say what is hard','Answer common questions'],'One recorded or live story'),
 ('time-goals','Time and goals buddy','teach','weekly','b','Support a learner with weekly planning and gentle follow-up.',['Plan the week together','Check in briefly','Celebrate progress'],'The agreed number of weeks'),
 ('community-host','Community host','community','weekly','i','Welcome new members and keep conversations friendly.',['Greet newcomers','Start useful discussions','Pass problems to the team'],'The agreed period'),
 ('event-crew','Online event crew','community','once','i','Help a webinar or bootcamp run smoothly.',['Check people in','Watch the chat','Help with links and sound'],'One event or an agreed series'),
 ('session-moderator','Session moderator','community','once','b','Guide questions and time in a live session.',['Collect questions','Keep time','Sum up at the end'],'One moderated session'),
 ('learner-support','Learner support helper','community','weekly','i','Answer simple questions from learners.',['Use the approved answers','Note what is missing','Hand over difficult cases'],'The agreed period'),
 ('campus-ambassador','Campus or workplace ambassador','community','project','i','Introduce the academy’s free activities at your college or workplace.',['Ask for permission first','Host one info session','Collect feedback'],'One agreed campaign'),
 ('alumni-connector','Returner and alumni connector','community','project','f','Bring back people who know the academy and introduce them to each other.',['Invite former learners','Introduce people','Share their news with consent'],'One agreed round of introductions'),
 ('writer','Article and story writer','create','project','b','Write a clear article or a short story for learners.',['Agree the topic','Write in your own words','Work with an editor'],'One published or accepted piece'),
 ('designer','Design volunteer','create','project','b','Create posters, slides or simple graphics.',['Follow the brand guide','Prepare two drafts','Hand over editable files'],'One agreed design set'),
 ('video','Video and clips editor','create','project','i','Turn long sessions into short, useful clips.',['Choose the best moments','Add subtitles','Check names and facts'],'One agreed set of clips'),
 ('voice','Audio story recorder','create','project','b','Record stories or lessons for people who prefer to listen.',['Read a sample','Record in a quiet room','Fix marked passages'],'One agreed set of recordings'),
 ('translator','Translator for local languages','impact','project','b','Make lessons understandable in Odia, Hindi or another language.',['Translate for meaning','Check AI drafts carefully','Keep a small glossary'],'One agreed set of texts'),
 ('accessibility','Accessibility tester','impact','project','b','Try our pages with a keyboard, a screen reader or large text and report what fails.',['Test a set of pages','Describe each problem','Test again after the fix'],'One test round with a report'),
 ('letters','Letters to students','impact','once','b','Write an encouraging letter to a student, shared through a school or partner.',['Use the simple guide','Leave out contact details','Send it to the team for review'],'One reviewed letter'),
 ('nonprofit-ai','AI helper for a nonprofit','impact','project','f','Help a small nonprofit use AI safely for one task.',['Understand the task','Set up a simple routine','Teach the staff'],'One working routine with notes'),
 ('digital-skills','Digital skills helper','impact','weekly','b','Help adults with first steps: email, forms, safe use of the internet.',['Go at their pace','Practice real tasks','Leave a one-page reminder'],'The agreed set of sessions'),
 ('green','Upcycling and green ideas','impact','project','b','Collect and test simple ideas for reusing materials.',['Try an idea at home','Take photos','Write the steps'],'One tested idea guide'),
 ('page-tester','Page and course tester','build','once','i','Try a page or lesson before others see it.',['Follow the test list','Note confusing parts','Suggest one improvement'],'One completed test'),
 ('github','GitHub contributor','build','project','b','Improve open learning material in our public repositories.',['Choose an open improvement','Make a small change','Respond to the review'],'One accepted contribution'),
 ('research','Research volunteer','build','project','b','Collect reliable sources on one topic.',['Agree the question','Record source and date','Mark what is uncertain'],'One source list with a summary'),
 ('subject-reviewer','Subject reviewer','build','project','f','Check learning material in the field you know best.',['Read with a critical eye','Correct errors','Suggest a better example'],'One reviewed module'),
 ('data-tidy','Data tidy-up volunteer','build','project','i','Clean public or sample lists so that others can use them.',['Follow the format','Remove duplicates','Log your changes'],'One cleaned list'),
]
