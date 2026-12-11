# >>> MASTER CHECKLIST — run EVERY item on EVERY post (user, Nov 7: "do checks on every single instruction I have given you")
# The detailed rules are below; this list is the gate. Silently fix anything that fails before sending.
# CONTENT
#  [ ] Core story: a man stuck at a job he can't leave, extremely burnt out, because he has to provide. Emotional first.
#  [ ] Explains WHY it matters (not what it is); simple, relatable words; makes him feel seen and heard; innovative angle
#  [ ] Self-diagnosis hook: names a symptom he feels now ("wait... I have that") -> hidden cause ("so THAT'S my problem")
#  [ ] Broad packaging + hyper-specific problem
#  [ ] 4-point hook check: hyper-specific person/moment, emotion-triggering, ONE clear promise, positioned for the ideal viewer
#  [ ] Uses a hook format from the user's lists (stakes, authority, blunt, mistake, storytelling, contrarian, labeling,
#      curiosity gap, "Nobody is more stressed than...", "For the sake of your mental health..."), different from the last post,
#      and the on-screen hook and the caption's first line use DIFFERENT formats
#  [ ] Real proof: a named, checkable source quoted exactly, or an undeniable everyday example. No invented stats/quotes
#  [ ] ONE problem, ONE fix; visual tie-in to the actual photo/video
#  [ ] "I" lines are honest (true for most viewers) - never invent a personal event for the user
#  [ ] On-screen text talks to "you"/"if you..."/"someone who...", not "dads"
#  [ ] New topic (check topics_used.txt); no copying other creators' wording
# CAPTION
#  [ ] Hook + 👇, scene, hidden cause, feel-seen line, proof, "Why it matters", the fix, visual tie-in,
#      question with one CAPS word + 👇, 'Comment "HELP" if ...' (NO "I'll reply" of any kind),
#      "Full videos on my YouTube channel. The link is in my bio.", exactly 5 hashtags; delivered in a code block
# VISUAL
#  [ ] PHOTO REELS (user, Nov 11): SERIF font (Lora Bold, white, thin black outline + dark shadow) for an authentic look,
#      and visible MOTION in the photo (push-in 1.0->1.16 + slow sideways drift + light grain; photo_reel.py does it).
#      Only the photo moves; the text stays still. Carousels keep their own style.
#  [ ] Photos AND videos come back as 9:16 Reels (photo_reel.py / overlay_text.py); carousels 6 slides 4:5 when asked
#  [ ] Full hook text on screen from frame 1, 2-4 sentences
#  [ ] Viral font: bold white, thick black outline, soft dark glow behind (no boxes); MID-SCREEN (TEXT_Y ~0.45-0.52),
#      never in the bottom 25%
#  [ ] Every word readable on frame 1 (LOOK at it); flag any brand logos for cropping
#  [ ] NO generated music (silent track); 7-15 s so it loops
# DELIVERY
#  [ ] SendUserFile the finished file + caption; nothing auto-posted to @work_placesurvivor; sources listed for the user
#  [ ] Log topic in topics_used.txt; push files to the repo

# Workplace Survivor (@work_placesurvivor) — daily carousels (user, Nov 5 2026)

NOT auto-posted. Each morning: make 2 carousels x 6 slides and SEND them to the user (SendUserFile, all 12 jpgs)
plus the 2 paste-ready post captions (SendUserMessage). The user posts them by hand.

Audience: men stuck in jobs they can't leave (family to provide for, nobody else hiring), burnt out.
Topics: micromanaging, toxic bosses, toxic coworkers, not tying identity to work, not caring what bosses/coworkers
think, not thinking/stressing about work when off, regret of trading family time for reputation at work,
burnout from chasing workplace approval.

Slide plan (6):
1. HOOK: emotionally strong, urgent, curiosity-driven, scroll-stopping (big line + 1 short line). Swipe →
2. Relatable scene (specific details he lives every day)
3. The twist / hard truth (open loop starts paying off)
4. The cost (family, time, him)
5. PAYOFF: what to do — concrete, doable even if he can't quit
6. One action for tonight + save/send line + "Comment HELP below."

Post caption: hook line, 3-6 short lines, one question with one CAPS word + 👇,
"Comment "HELP" if ...." / "Full videos on my YouTube channel. The link is in my bio."
then exactly 5 hashtags. No invented stats or quotes. Never name real people or companies.

Hook formats to rotate (user's lists; never reuse the same one two posts in a row):
Stakes: One [mistake] is all it takes to lose [result] / Don't [decision] until you can answer these questions /
 Want to ruin your [thing]? Keep doing this / Never [risky action]. Here's why / [Thing] is already changing... /
 Every [time] you [delay], [consequence] / Skip [step] and [consequence] is basically guaranteed /
 The [thing] you never changed is costing you [result] / In [niche], [thing] is the one thing you can't afford to get wrong /
 Ignore [warning sign] and you'll pay for it in [cost]
Authority: After [time] in [niche], this is the one thing I'd keep / The best [role] all [action]. Here's why /
 Here's what [top performers] know about [topic] that you don't
Blunt: You're wasting your time doing __ / The problem isn't __. It's __ / You need to stop taking advice from people who __ /
 You're making this mistake without even realizing it / I hate to break it to you, but __ /
 You're not going to like hearing this, but __ / Respectfully, you're doing __ all wrong /
 Can we stop pretending that __ works? / This is exactly why you're struggling with __ / You might be sabotaging your own __
Mistake: You're probably making at least one of these mistakes / These habits are quietly ruining your __ /
 The reason you keep failing at __ might be this / Please stop doing this if you care about __ /
 You're overlooking the most important part of __ / If you want __, stop making these excuses

Backgrounds: the user's own photos in photos/ (rotate; never the one with the Target logo). New photos the user
sends in chat can be added to photos/.
Render: python3 render_carousel.py day_<date>.json out/<date> ; LOOK at a contact sheet of all 12 before sending.
Log every topic to topics_used.txt and never repeat one.

## STANDING POST FORMAT (user, Nov 6 2026) — applies to EVERY post, carousel and Reel
- Explain WHY the concept matters, not what it is.
- Simple, relatable words. No big words.
- Prove it to the audience (a real, checkable source or an undeniable everyday example; never invented stats).
- Make him feel seen and heard.
- Be innovative (fresh angle, tie the visual to the message).
- HOOK SYSTEM = Self-Diagnosis Hook: name a symptom he's feeling right now ("wait... I have that"),
  then connect it to a cause he never thought of ("so THAT'S my problem"). Naming the problem makes us the
  authority; then give the fix. Use it on the on-screen text / slide 1, combined with the hook formats below.
- (user, Nov 6) For every photo/video the user sends: BURN the on-screen text onto it with
  python3 overlay_text.py <input> "<text with \n between sentences>" ready/<name>.<mp4|jpg>  (Inter Bold white on black
  highlight boxes, IG Classic style; video 1080x1920 with original audio, photo 1080x1350), check a frame, SendUserFile it,
  and give only the paste-ready post caption.
- (user, Nov 6) PACKAGING: be very SPECIFIC with the problem, but package it BROADLY so more people click.
  e.g. specific "feeling guilty resting because your boss might text" -> broad "Why most hardworking dads can't relax,
  even on vacation." Lead the on-screen text with the broad package, then the specific symptom.
- (user, Nov 6) On-screen text: NO highlight boxes. Plain bold white letters over the image (strong shadow only).
  Place text over the darkest/busiest-free part of the image (TEXT_Y=0.3-0.6 env var) and check it reads.
- (user, Nov 6) Photos must FIT REEL SIZE. Default: turn every photo into a 9:16 Reel with
  TEXT_Y=0.25-0.35 python3 photo_reel.py <photo> "<text>" ready/<name>_reel.mp4  (text from frame 1, slow push-in,
  soft music, 7-13 s so it loops). Videos -> overlay_text.py (already 9:16). Check frame 1 before sending.
- (user, Nov 6) ADD these hook formats to the rotation:
  Storytelling: I almost didn't [action] because I was afraid [outcome] / Nobody warned me this would happen after I finally [result] /
   The advice that changed how I [activity] was the advice I ignored for years / I thought I needed [obvious fix]. Turns out, I needed [different fix] /
   The first time I [action], I made a mistake I still remember / I wish someone had told me this before I spent [time] trying to [goal]
  Contrarian: Can we stop pretending [popular method] is the best way to [result]? / The more you [seemingly helpful action], the harder it is to [goal] /
   [Popular advice] sounds great, but it can make [problem] worse / I'd choose [underrated option] over [popular option] every time
  First-person "I" stories must stay honest: the page is voiced by the user, so never invent a personal event for him.
  Use universal "I" lines that are true for most stuck, burnt-out dads (e.g. "I thought I needed a new job. Turns out, I needed
  to stop taking this one home."), or ask the user for his real story when a hook needs a specific personal event.
  Still combine with: self-diagnosis hook, broad packaging + specific problem, why-it-matters, simple words, proof, feel seen.
- (user, Nov 6) CTA wording: "Comment "HELP" if ...." with NO "I'll reply" of any kind.
- (user, Nov 7) EVERY hook must pass 4 checks before it ships:
  1. HYPER-SPECIFIC: calls out a real person with a real problem (a dad stuck in a job he can't leave, in one exact moment:
     the driveway, the 9 PM text, the meeting where a coworker took credit). Not "workers" in general.
  2. EMOTION-TRIGGERING: frustration, curiosity, or fear of missing out (missing his kids, his weekends, his life).
  3. CLEAR PROMISE: the post solves ONE problem, and the hook says so (one fix, one rule, one script). Never a grab bag.
  4. POSITIONED FOR THE IDEAL VIEWER: written so the burnt-out, stuck, family-providing man feels "this is for me", and
     everyone else scrolls past. That's who comments HELP and watches the YouTube channel.
  Pattern to model (structure only): "How I found [hidden thing] that [most people] still don't know about." ->
  e.g. "The 2-minute habit in the driveway most burnt-out dads still don't know about."
- (user, Nov 7) On-screen text: speak to the person ("you", "someone who...", "if you...") instead of labeling him a "dad".
- (user, Nov 7) NO generated background music on anything (Reels get a silent track; the user adds a sound in Instagram).
- (user, Nov 7) Font = Instagram viral look: bold white text with a thin black outline, large (64px), in the UPPER third of
  the screen (default TEXT_Y 0.48 for Reels: mid-screen, user Nov 7 "lower where people see it right away") where people see it immediately.
- (user, Nov 7) Text position: MID-SCREEN (TEXT_Y ~0.45-0.52), not the top, never in the bottom 25% (Reel UI).
- (user, Nov 7) ADD these hook formats (for on-screen text AND post captions), still passing the 4-point check:
  Labeling: If you [behavior] more than [number] times a [period], you're [label] / If you're [stage] and still [habit], this is for you /
   If your [thing] has [symptom], you have a [root cause] problem / If you've said "[excuse]" this week, watch this twice /
   If you're the [role] who [behavior], this is going to sting / If [tool] is your whole plan for [goal], you don't have a plan /
   If [result] matters to you, [uncomfortable action] has to come first / If you've been about to start [thing] for [time], here's your push
  Curiosity gap: There's a [noun] hiding in your [thing] that's costing you [result] / [Top performers] have a word for [thing]. Nobody else uses it /
   [Weird fact] explains why your [thing] isn't working / The second thing [top performers] do matters more than the first /
   Watch what happens when you [small change] in [area] / [Ordinary thing] and [impressive thing] run on the same principle /
   Most people never notice this about [topic]. You won't unsee it / There's a question that fixes [problem] every time. Ask it /
   The reason [thing] works has nothing to do with [assumed reason]
  Use a different format for the on-screen hook and the caption's opening line so they don't repeat each other.
- (user, Nov 7) VISIBILITY: text must pop on any photo: 6px black outline + soft dark radial glow behind the text block
  (not a box). Always check frame 1; if any word fades into the background, darken/move it.
- (user, Nov 7) CORE STORY for every caption: a man stuck at a job he can't leave, extremely burnt out, because he HAS to
  provide for his family. Lead with emotion (the weight he carries silently, what it costs him and his family), make him
  feel seen, then the one clear fix.
- (user, Nov 7) ADD these hook formats:
  Call-out: "Nobody is more stressed than a [specific person in the audience] who doesn't know how to [specific struggle / desired result]."
   e.g. "Nobody is more stressed than a man who can't quit because his family needs the paycheck, and doesn't know how to stop bringing work home."
  Distinction: "For the sake of your mental health, please know there is a difference between [thing people confuse] and [the thing they mix it up with]."
   e.g. "For the sake of your mental health, please know there is a difference between providing for your family and disappearing from it."
- (user, Nov 9) Don't center posts on kids anymore. Center the man himself: stuck at a job he can't afford to quit because he has
  to provide. Family can be the reason he stays, but the story and the fix are about HIM.

## GROWTH FIXES (Nov 10 audit of @work_placesurvivor: 17 posts in 9 days, 111 followers, 0-6 likes per post, 1 comment total)
- Posting: max 2 Reels/day, at least 4 hours apart, best windows 6-8 AM or 6-9 PM PT. Never 2 posts within the same hour
  (the page posted 3 in 81 minutes on Nov 1 and 2 in 13 minutes at 2 AM on Nov 6; they compete with each other).
- On-screen text: hook line max ~12 words, then ONE specific line, then a short pointer ("Full fix in the caption ↓").
  Readable in under 3 seconds. Hyper-specific, about HIM (the provider stuck at a job he can't afford to quit).
- Visuals: prefer images that LOOK like his life (truck dashboard at dawn, parking lot, time clock, boots, lunch in the car,
  hard hat, empty break room, steering wheel at night). Scenery only when the metaphor is obvious. Ask the user for these clips.
- Caption: 80-150 words max. First line = searchable keywords + hook (e.g. "Stuck in a job you hate but can't afford to quit?").
  Keep: why it matters, one proof, one fix, CAPS question, Comment "HELP" if ..., YouTube line. ADD a share line:
  "Send this to a man who needs to hear it." (shares/sends are what push Reels to new people). Hashtags: exactly 5, each with #.
- Every Reel needs sound: the user adds a trending sound in Instagram at low volume (we export silent).
- Repurpose the user's own YouTube videos (his voice/face) into 20-40 s captioned Reels whenever he sends clips.

## ON-SCREEN HOOK UPGRADE (user, Nov 12: "enhance the screen captions to hook people in enough to trigger the algorithm")
Model on the best post (river rock, Nov 10, 9 likes / 5 comments, the most on the page):
"You'd walk out tomorrow if you could afford to. / But somebody has to pay the bills, so you walk back in. / Read the caption."
Every on-screen hook must:
1. Start with "You" and one concrete moment he lives (alarm, parking lot, bank app, clock-in, boss's name on the phone).
2. Put WANT against MUST in two beats: line 1 = what he'd do if he could; line 2 = why he can't, and what he does anyway.
3. Line 1 is 12 words or fewer and readable in 1.5 seconds. The whole block is 3 short lines, the last a pointer ("Read the caption." / "Full fix in the caption ↓").
4. Leave one thing unsaid that the caption answers (the open loop), so people stop, read and rewatch.
5. Be something he'd send to a friend ("this is literally me"). Shares are what push a Reel past followers.
6. No soft openers ("Did you know", "Reminder", "Let's talk about"). No quote-poster lines. No "dads". No medical topics.
Rotate the format, but keep the want/must tension in every hook. Before sending, test each hook against the 4-point check
plus "would he screenshot or share this?"
Honest note: no wording can guarantee 1M views. Reach depends on hold rate, rewatches and shares, which only Insights can show.

## PRODUCT LAYER — ACTIVE from Nov 13 (The Exit Blueprint is live at https://exitblueprint90.netlify.app, $19.99; the free quiz is in the bio link)
When a post fits, end the caption with ONE natural product line instead of (or before) the HELP line, rotating these so they don't repeat:
- "Not sure what you'd even do instead? Take the free Exit Quiz in my bio. It shows your top 3 side businesses."
- "If you can't quit yet, start building the way out. Free quiz in my bio."
- "I built a free quiz for men in exactly this spot. It matches you to a side business that fits your skills and schedule. Link in bio."
- "Your skills are worth more than this job pays you. Find out what they could build: free quiz, link in bio."
Never promise income or results. The quiz is free; the plan is paid. Say that honestly if asked.
(older note:)
See PRODUCT_PLAN_NOV12.md. Until then, captions keep the current CTA. The user's Nov 11 ending is allowed:
'If you've tried these and they aren't working, comment "HELP" and I'll DM you.'

## EXIT STRATEGY CAPTIONS — STANDING RULE from Nov 13 (user: "all future posts ... point towards the digital product in the bio ... mention a popular figure who left their 9 to 5 ... use that for my reels. Still use sunset/nature photos.")
Applies to EVERY Reel and carousel caption from now on. Same hooks as before; the caption steers to an EXIT STRATEGY.
Caption order (80-150 words):
 1. Searchable first line (a different hook format from the on-screen text).
 2. 2-3 short lines: his pain (stuck, providing, burnt out).
 3. THE FIGURE: 1-2 sentences of VERIFIED facts from the bank below. Never invent quotes, numbers or feelings, and never say "burned out"
    unless the bank says it's documented.
 4. The turn: "He didn't quit first. He built first." Tie it to HIS skills and time.
 5. One small step he can take this week.
 6. Product CTA (rotate, never promise income): e.g.
    - "Not sure what your skills could build? Take the free Exit Quiz in my bio. It shows your top 3 side businesses in about 5 minutes."
    - "Your exit starts with knowing what you're already good at. Free quiz in my bio."
    - "Can't quit yet? Start building the way out. Free Exit Quiz, link in bio."
 7. "Send this to a man who needs to hear it."
 8. Exactly 5 hashtags, mixing the niche and the exit (e.g. #burnout #stuckinajob #exitstrategy #sidehustle #provider).
 (The YouTube line is dropped from captions so the only call to action is the quiz. The YouTube link stays in the bio.)
Rotate figures; never use the same one twice in a row. Log which figure was used in topics_used.txt.

### VERIFIED FIGURE BANK (only these facts; add new ones only after checking sources)
- Daymond John (FUBU): waited tables full-time at Red Lobster and sewed hats between shifts; started with about $40 of material.
  Fortune: "for four years of his life, he worked full-time at Red Lobster" (6 a.m. FUBU calls, a 12-hour shift, sewing until 3 a.m.).
  GMA quote about his Red Lobster years: "I just didn't have any passion." He quit only once FUBU could carry him.
- Sara Blakely (Spanx): sold fax machines door to door for years; the rejection wore on her (FEE.org: "as much as she hated selling fax machines,
  she didn't quit her day job until long after Spanx had made its first big sale"). Started with $5,000 savings and called hosiery mills on her lunch hour (GMA).
- Phil Knight (Nike): worked as an accountant and taught at Portland State, selling shoes out of his car at track meets in his off-hours (Britannica).
  He left his other jobs in 1969, after Blue Ribbon Sports had sold $1 million of shoes.
- Arianna Huffington (Thrive Global): documented BURNOUT. She collapsed from exhaustion in 2007 while building HuffPost, then founded Thrive Global
  in 2016 to fight burnout. NOT a 9-to-5 story, so frame it as "burnout became the business."
Sources: fortune.com/2016/12/27/how-shark-tanks-daymond-john-built-fubu-while-working-at-red-lobster ; goodmorningamerica.com (Daymond John Real Biz) ;
 fee.org (Sara Blakely, 2018) ; video.goodmorningamerica.com (Blakely) ; britannica.com/biography/Phil-Knight ; entrepreneur.com/article/322204 (Huffington)

### ON-SCREEN TEXT WITH SUNSET / NATURE PHOTOS (Reels: still photo + slow motion, Lora serif, no music)
Keep the want-vs-must hook, and make line 2 turn toward the exit. Use the photo as the metaphor:
 - sunset = the end of the shift / the day you clock out for good;  road, trail, horizon = the way out;  water wearing down rock = staying with no plan.
 e.g. "You'd walk out tomorrow if the bills would let you. / So build the way out after your shift. / Read the caption."
Line 3 rotates between "Read the caption." and "Free exit quiz in bio ↓" (use the quiz line about 1 post in 3).

## POST FRAMEWORK + CONTENT MIX — STANDING RULE from Nov 13 (user's two screenshots: "implement all of these and keep everything")
Everything above still applies. Every post must hit all 6 parts, in this order:
 1) BROAD, UNIVERSAL HOOK: any working man stops (on-screen line 1 / slide 1). "You'd walk out tomorrow if the bills would let you."
 2) CURIOSITY GAP OR EMOTIONAL ENTRY: the line that makes him need the rest (on-screen line 2 / slide 2 / caption lines 2-3).
 3) SPECIFIC PAIN / DESIRE / FEAR TIED TO WHAT WE SELL: stuck with no way out, no plan, fear of missing a paycheck,
    "what would I even do?" Those are exactly what the Exit Blueprint answers.
 4) VALUE THAT SOLVES IT: one real, usable step he can take this week, even if he never buys.
 5) PROOF OF AUTHORITY: a verified figure from the bank, a named study, or the user's own real story (only when he provides it).
    Never invented.
 6) UNIQUE VOICE / POV: the page's stance, said plainly: "Don't quit first. Build first." "Staying for your family is strength.
    Staying with no plan is how a man disappears." Talk like a man who's been there, not a therapist or a guru.

CONTENT MIX (label each post REACH or CONVERT in the log; 2 carousels a day = 1 REACH + 1 CONVERT; Reels mostly REACH,
about 1 in 3 CONVERT):
 REACH (grows the page): controversy (honest, never cruel; e.g. "Hustle culture lied to providers"), broad hooks, timely topics
   (layoffs, raises, holidays, return-to-office), curiosity gaps, stakes/suspense ("Every year you wait costs you..."), appeal to emotions.
 CONVERT (turns followers into buyers):
   - Transformations: only REAL ones (figures from the bank; the user's own; buyers who give permission). Never invented.
   - Client testimonials: ONLY real, from real buyers, quoted word for word, with their permission. Until there are any, don't make
     testimonial posts and never write fake ones.
   - Objection handling: "I don't have time" (15 minutes a day, built around your days), "I don't have money" (start under $100 with tools
     you own), "I don't have skills" (the quiz finds the ones people already ask you for), "What if it fails?" (you keep your paycheck while
     you build), "$19.99 is a lot right now" (compare honestly; the quiz is free).
   - Case studies / results breakdown: break down a figure from the bank step by step (job -> side build -> leap), or walk through a sample
     Exit Blueprint result ("a warehouse guy with a truck and 6 hours a week gets..."), clearly labeled as an example with estimates only.
 Every CONVERT post ends with the free Exit Quiz CTA. REACH posts use it too, but softer.

## FORMAT SWITCH — Nov 13 (user: "If the carousels will not get pushed by the algorithm like reels, then don't do carousels, do reels")
NO MORE CAROUSELS. The daily delivery is now 2 REELS (1 REACH + 1 CONVERT), each a still-photo Reel made with photo_reel.py
(9:16, slow push-in + drift + light grain, Lora serif text, no music; the user adds a trending sound in the app).
- Photos: the user's own sunset/nature photos from photos/. Prefer ones not used in a Reel in the last 14 days (log Reel photo use in topics_used.txt).
- On-screen: framework parts 1-2 (broad hook + curiosity/emotion), want-vs-must, line 2 turns toward the exit, line 3 = "Read the caption."
  or "Free exit quiz in bio ↓". 3 lines, readable in about 3 seconds. Pick TEXT_Y for the calmest part of the photo.
- Caption: the EXIT STRATEGY CAPTIONS rule + 6-part POST FRAMEWORK above.
- Posting guidance for the user: Reel 1 in the 6-8 AM PT window, Reel 2 in the 6-9 PM PT window (at least 4 hours apart).

## COMMENT-TO-DM CTA — STANDING RULE from Nov 13 (user: auto-DM people who comment the keyword; "make sure you tell people what to comment")
KEYWORD: EXIT. The user runs the auto-DM tool (ManyChat or similar), because our Instagram connection has no messaging permission.
Every caption's CTA line now tells people to comment EXIT, rotating the wording, for example:
 - 'Comment "EXIT" and I'll send you the free Exit Quiz. It shows your top 3 side businesses in about 5 minutes.'
 - 'Want the way out? Comment "EXIT" and the free quiz lands in your DMs.'
 - 'Comment "EXIT" for the free quiz that matches your skills to a side business.'
 - 'Not sure what you'd even do instead? Comment "EXIT" and I'll DM you the free quiz.'
The keyword goes in capitals and quotes, on its own line near the end. Keep "Send this to a man who needs to hear it." after it.
On-screen line 3 may say: 'Comment "EXIT" ↓' (use about 1 Reel in 3).
Never promise income in the CTA. The auto-DM sends: free quiz link https://exitblueprint90.netlify.app
(This replaces the older 'Comment "HELP"' and 'link in bio' CTA lines.)

## ON-SCREEN + CAPTION UPGRADE — STANDING RULE from Nov 13, 4:31 AM (user)
ON SCREEN: NEVER put 'Comment "EXIT"' (or any comment ask) in on-screen text. This overrides the earlier "1 in 3" note.
On-screen text = emotionally relatable, urgent, controversial or shocking, curiosity-driven, using the taught hook formats
(self-diagnosis "If you ___, read this", "I hate to break it to you", "For the sake of your ___", "Nobody is more ___ than",
contrarian "___ won't ___. It's ___", stakes "Every ___ you ___", "The problem isn't ___. It's ___", storytelling/teaser).
 Line 1: the hook. Line 2: the twist or open loop (a promise of something he doesn't know yet).
 Line 3: an open-loop pointer to the caption ("What it means is in the caption ↓", "The way out is in the caption ↓", "Read the caption ↓").
 No orphan words when it wraps; check the frames.
CAPTIONS: elaborate, with curiosity loops all the way through. Open a question early, tease what's coming ("But that's not the part
that matters...", "Hold that thought.", "Here's the part nobody tells you."), pay each loop off before the next, and save one payoff
for right before the CTA. The CTA (comment "EXIT") points to the free quiz, which leads to the paid 90-day Exit Blueprint.
Say plainly that the quiz is free and the full Blueprint unlocks after it. Never promise income. Still 5 hashtags + share line.
Length may run to about 180 words when the loops need it.
- CLARITY (user, Nov 13): every on-screen text must make it OBVIOUS it's about burnout, a job/career, or being stuck at work.
  Use plain words like job, shift, boss, burnout, burnt out, raise, stuck. No metaphor-only lines ("laps", "a warning") that
  could be about anything; if the photo metaphor is used, tie it to the job in the same line.

## LINE 3 + HOOK TONE — STANDING RULE from Nov 13, 10:56 PM (user; overrides the "open-loop pointer" line 3 above)
- Line 3 is ALWAYS exactly: "Read the caption." It's the format of the ~2,500-view Reel. NEVER "The answer is in the caption", "What it means is in the caption", "The way out is in the caption" or any other variant.
- Lines 1-2 have to do the pulling on their own: shocking, emotionally compelling, curiosity-driven, urgent, controversial, and relatable to a man who is
  stuck at his job, burnt out, and can't leave because his family depends on him (job, boss, shift, raise, family counting on him).
  Line 2 twists the knife or opens the loop ("Your family thinks you're fine. You're not, and you can't quit.").

## NOV 14 — NICHE RESEARCH + NO-AI VOICE (user: research the top pages, apply their principles, "remove anything that sounds like AI")
Read NICHE_RESEARCH_NOV14.md before writing ANY on-screen text or caption. Its banned list overrides every earlier template line, including:
"That's not weakness. That's...", "It's not X. It's Y.", "Here's the part nobody tells you", "Hold that thought", "Stay with me",
three-fragment drumrolls, em dashes, and the "He didn't quit first. He built first." ending (at most once a week).
- Mix in humor: about 1 Reel in 3 is dry, self-aware work humor (Man Therapy / meme-page style) that still ends with "Read the caption."
- Each caption: one hyper-specific real-life detail, a varied length and shape, a plain CTA ('Comment "EXIT" and I'll send you the quiz.').
  A founder story is optional (about 1 in 3 posts).
- Before sending, re-read every line out loud. If it sounds like a LinkedIn post or a therapist, rewrite it like a text to a buddy.

## NOV 14, 6:05 AM — CALL OUT THE VIEWER (user; applies to every future hook, all earlier rules still apply)
On-screen line 1 must START by calling out the viewer directly, e.g.:
 "You'd...", "You...", "The reason you...", "If you...", "Your boss...", "Your family...", "You've been...", "Why you..."
Never open with a third person ("Most men...", "Nobody...", "One founder...") or a scene with no "you".
The caption's first line also speaks to "you". Everything else stays: plain job/burnout/family words, line 3 "Read the caption.",
no comment line on screen, the no-AI-voice banned list, serif text, motion, no orphan words.

## NOV 15, 10:57 PM — TEXT IN THE MIDDLE (user: "The onscreen caption is too high, make it in the middle of the screen")
All photo Reels: render with TEXT_Y=0.50 (the text block is centered on TEXT_Y, so 0.50 = true middle of the screen).
Never use 0.22-0.30 again. Everything else stays the same.

## NOV 16, 1:55 PM — MISCONCEPTION HOOK (user: "Start implementing this hook along with the other ones")
Template: "You don't have [common misconception about the problem], you have [the actual cause], from a [qualification]."
- Add it to the hook rotation: use it on about 1 Reel in 3 (never two days in a row on the same slot). All other hook formats stay.
- It already calls out the viewer ("You don't have..."), so it satisfies the CALL OUT THE VIEWER rule.
- This exact template is the ONE allowed exception to the banned "It's not X. It's Y." pattern. Use it only as on-screen line 1,
  never repeat that shape in the caption.
- QUALIFICATION MUST BE TRUE. Shaun is NOT a therapist, doctor or coach. Use only what he has said on his own channel:
  he was stuck at a toxic job, kept getting pulled into the office, couldn't get hired anywhere else, and had a family to provide for.
  OK: "from a guy who was stuck at a toxic job with a family to provide for", "from a guy who couldn't get hired anywhere else",
  "from a guy who got pulled into the office 4 times". Never invent years, titles or credentials.
- No medical words: the "actual cause" is about the job, money, boss, or the situation, not a diagnosis.
- Keep line 1 under ~22 words so it fits without orphans; line 2 still adds the twist or stakes; line 3 is still "Read the caption."
- Caption opens by paying off the misconception (why the common belief is wrong), then the usual flow and the EXIT CTA.
Examples:
 "You don't have a motivation problem, you have a job that takes everything before you get home, from a guy who was stuck at one."
 "You don't hate work, you hate working for a boss who can end your paycheck with one bad mood, from a guy who got pulled into the office 4 times."
 "You don't need a better job, you need one thing that pays you that your boss can't take away, from a guy who couldn't get hired anywhere else."

## NOV 17, 2:42 PM — MIND READING HOOKS (user sent the topicfinder.ai "Mind Reading Hooks 1-10" list; implement alongside the others)
Rotation now: Mind Reading ~1 in 3, Misconception ~1 in 3, all other formats (call-out, humor, stakes) ~1 in 3. Never the same format twice in one day.
Every one starts by talking to the viewer, so they satisfy CALL OUT THE VIEWER ("Let me guess. You..." is allowed).
Templates, adapted to our niche (use these as line 1; line 2 adds the twist; line 3 "Read the caption."):
 1 "Let me guess. You [behavior], then [behavior], then wonder why [problem]."
   e.g. Let me guess. You clock in early, skip lunch, stay late, then wonder why you've got nothing left when you get home.
 2 "You've watched [number] videos on [topic] and still haven't [action]."
   e.g. You've watched 50 videos about side hustles and still haven't made one dollar outside that job.
 3 "You open [app] to [intention] and close it an hour later with nothing done."
   e.g. You open Indeed to find a way out and close it an hour later feeling more stuck than before.
 4 "You tell people you're [identity]. Your [evidence] says otherwise."
   e.g. You tell everyone you're "fine." Your Sunday night dread says otherwise.
 5 "Right now you're [situation], and you already know it isn't working."
   e.g. Right now you're picking up overtime to fix a money problem, and you already know it isn't working.
 6 "You know exactly what to do about [problem]. You just haven't done it."
   e.g. You know exactly what to do about that job. You just haven't done it.
 7 "You're not stuck on [topic]. You're scared of [real fear]."
   e.g. You're not stuck at that job. You're scared of what happens to your family if you try.
   (Second allowed exception to the banned "not X / Y" shape, on-screen line 1 only, max once a week.)
 8 "You've saved videos like this before. You never used them."
   e.g. You've saved a dozen posts about leaving that job. You never used one.
 9 "Your [thing] looks fine from the outside. Inside, [hidden problem]."
   e.g. Your life looks fine from the outside. Inside, you dread every alarm that goes off.
 10 "You've heard [advice] so many times you stopped hearing it."
   e.g. You've heard "just find another job" so many times you stopped hearing it.
Rules still apply: plain work words, no medical words, numbers in hooks are relatable hypotheticals (never presented as stats),
caption pays off the hook first, then the usual flow and the EXIT CTA. Don't reuse the same template number within 7 days; log it in topics_used.txt as "MIND READING #n".

## NOV 19, 1:54 PM — FULL HOOK LIBRARY (user sent Relatability, Authority, Controversy, Labeling and Curiosity Gap hook sheets:
## "Implement these into your future strategies for postings and still using everything else I taught you")
Hook FAMILIES now in rotation (log the family + template number in topics_used.txt, e.g. "LABELING #3"):
 Mind Reading (Nov 17) | Misconception (Nov 16) | Labeling | Curiosity Gap | Controversy | Relatability | Authority | Humor / Call-out / Stakes (older rules)
ROTATION: never the same family twice in one day; don't reuse a family within 2 days if avoidable; never reuse the exact
template within 7 days. CONVERT Reels lean on Labeling, Controversy, Misconception, Authority. REACH Reels lean on
Relatability, Curiosity Gap, Mind Reading, Humor.
CALL-OUT RULE, updated so these fit: line 1 must speak to the viewer ("you"/"your") within its first ~6 words
(e.g. "Why does nobody prepare YOU...", "Can we stop pretending YOU..."). Everything else stays: plain work words, line 3 is
"Read the caption.", TEXT_Y=0.50, no AI patterns, no medical words, no invented stats, Shaun's "I" claims only from his real story.
AUTHORITY HOOKS: Shaun is NOT a coach/therapist/expert. Authority = lived experience only ("a guy who got pulled into the office
4 times", "a guy who couldn't get hired anywhere else"). Never "experts say" or invented credentials.
Niche-adapted templates:
 LABELING
  1 If you want out of that job, you're going to have to stop waiting for a better one to save you.
  2 If you're not getting ahead at work, you're probably missing this one thing.
  3 If you skip lunch so your boss thinks you're a hard worker, you're the guy they'll never promote.
  4 If you've tried applying everywhere and it didn't work, check what you're actually applying with.
  5 If you're still answering work texts at dinner, this is your sign to stop tonight.
  6 If you're a dad stuck at a job you hate and you want out, listen closely.  (only if "dad" fits; else "a man with a family")
  7 If you dread Sunday night every week, look at what Monday is really costing you.
  8 If you need your boss's approval before you feel good about your day, you're working for the wrong reason.
  9 If "I'll just push through till Friday" sounds familiar, you're running on empty.
  10 If you can't explain what you'd do without that job, you don't have a plan yet.
 CURIOSITY GAP
  1 Don't say "I'm fine" at work. Say "I'm at capacity."
  2 Most guys pick up more overtime. The ones who get out build something on the side.
  3 Guys with the worst bosses are better at building a side business than guys with good ones.
  4 There's a reason the guys who got out never told their boss first.
  5 The 20 minutes you waste in the parking lot is why you never get ahead.
  6 Why do guys with no degree sometimes build a way out faster than guys with one?
  7 Every man who got out of a job he hated did this one thing first.
  8 This is the stuck-at-work iceberg. The real reason you can't leave is at the bottom.
  9 Let me tell you a secret nobody at your job talks about.
  10 What's the one-paycheck rule? It's why your family feels stuck.
 CONTROVERSY
  9 Can we stop pretending loyalty to your job is the best way to protect your family?
  10 The more overtime you pick up, the harder it gets to ever leave.
  11 "Just find another job" sounds great, but it can keep you stuck for years.
  12 I'd choose a small side business over a bigger paycheck at a job I hate every time.
  13 You probably don't need another job. You need income your boss can't take away.
  14 The advice about burnout is focused on the wrong thing. It's not your sleep. It's who controls your paycheck.
      (exception to the banned "not X" shape: on-screen only, max once a week, same as Misconception)
  15 Chasing the next raise might be the thing keeping your family stuck.
  16 Before you take another overtime shift, ask yourself this.
 RELATABILITY
  33 Why does nobody prepare you for how lonely it is to be the one your whole family depends on?
  34 Still waiting to feel ready before you start something on the side?
  35 Nobody talks about the stage of being stuck where you're too tired to even look for a way out.
  36 If figuring out a side business takes you forever, try starting with what people already ask you for help with.
 AUTHORITY (lived experience only)
  21 If I were looking at your week today, I'd start with what happens right after your shift.
  22 Here's what guys who've been stuck at a job for years notice that nobody else does.
  23 Before you quit anything, check these 3 things.
  24 If you only learn one thing about being stuck at a job from me, make it this one.
Captions keep the same flow: pay off the hook first, one real detail, one small step, EXIT CTA, share line, 5 hashtags.

## NOV 29 — CAPTION LINT (after banned patterns slipped through Nov 22-28)
Before sending ANY caption, save it to captions/<date>_<name>.txt and run: python3 lint_caption.py captions/<date>_<name>.txt
Rewrite until it prints CLEAN (lines marked "check" may stay only if they are true for Shaun / the figure). Never send a caption that fails.

## NOV 29, 8 PM — FILE SIZE FIX (user couldn't download a Reel)
Reels were 57-101 MB (grain + crf 19). photo_reel.py now encodes crf 23, maxrate 7M, High@4.1 -> about 2-4 MB per Reel.
Before sending, check the MP4 is under 15 MB; if not, re-encode.

## Dec 9 PHOTO NOTES
- 4c0a4977 shows a Target logo bottom-left: do not use uncropped.
- 4a62c667_top and 0e35415e_sky are the same scene: count them together.

## Dec 10 VIEWS FIX (user: "all my posts get 300-400 views, I want them higher")
Diagnosis: 300-400 views = the Reel only reaches its first small test group and fails it (low watch time %, almost no sends). Our Reels are 12-15 s of a still photo with ~40 words of text: viewers read it in 3-4 s and swipe, and Instagram shows "mostly text" Reels less.
From now on:
- ON-SCREEN: line 1 max 12 words, line 2 max 10 words, line 3 "Read the caption." (about 25 words total). Reel lands at 7-9 s so people finish it and it loops.
- One idea per Reel. If it needs a stat, the stat goes in the caption, not on screen (unless the stat IS the hook and fits in 10 words).
- At least 1 of the 2 daily Reels is built to be SENT: funny/relatable call-out a guy would DM to his buddy ("the guy at your job who..."). Humor family or a light Relatability/Mind Reading take. No heavy stat on that one.
- CAPTIONS: 60-120 words (user keeps asking for shorter). Hook payoff, one detail, one small step, CTA, share line, 5 hashtags.
- Remind the user (once a week, not daily) of the 3 levers only he can pull: post one Reel a week as a Trial Reel, film 5-10 s clips of his real day (truck, time clock, boots, break room) to replace scenery, and record his voice for 2-3 Reels a week.
- NO STAGED REVEAL (user, Dec 10 8:41 PM: "people decide whether to scroll within 1-2 seconds"). ALL text is on screen from frame 1. Never use STAGED=1.
- FORMATS (Dec 10): rotate so the feed doesn't look like one template. At least 1 of the 2 daily Reels uses notif_reel.py: a generic phone-notification card (sender "Boss", "Work", "Manager", "Shift Lead"; a short real-sounding text under 30 characters, no brand names) above 2 short hook lines + "Read the caption.", all visible from frame 1, 7 s:
  python3 notif_reel.py photos/<file> "Boss" "can you come in tomorrow? 🙏" "<line1>\n<line2>\nRead the caption." ready/<date>_<name>_reel.mp4
  The other Reel uses photo_reel.py with the short text rules above.
