# Storyboard: design 09, "Start with a question"

Design 09 (`previews/09-question.html`) is a new direction, not another version of designs 04 to 08. It was
built on 15 Dec 2026 in answer to one brief: show how a marketing site for a financial adviser would be built
if the structure were open. It is a preview: not production, and kept out of search like the rest of the site.
Designs 01 to 08 are unchanged.

---

## The idea

The other designs show the visitor a story. This one gives the visitor something to do, because the job of the
page is one thing: get a first message sent.

Two things stop people messaging a financial planner. They expect a sales pitch, and they do not know what to
say. Her own line answers the first: "I believe good financial planning starts with a conversation, not a sales
pitch." The page answers the second by handing the visitor the words.

1. **The hero is a question, not a claim.** One question a visitor might arrive with fills the first screen.
   There are seven, one for each stage of life, and the colour of the page turns with each. "Ask Carine this"
   opens WhatsApp with that question already written.
2. **The visitor builds the first message.** Fourteen questions are listed under seven stages. Each one
   chosen is added to a message that follows the visitor down the page and waits, ready to send, at the end.
3. **The rest of the page is the conversation.** Each section heading is the visitor's next question and
   Carine's approved words are the answer. What can you help me with? What happens after I message you? How do
   I know you're licensed?
4. **"Check me before you message me."** Her representative number is shown large, with a copy button and a
   link to the MAS register. Nothing on the page asks to be taken on trust.

## The page

| # | Section | Heading (new, Draft) | Her words, kept | What the visitor can do |
|---|---|---|---|---|
| 1 | Hero | Seven questions, one shown at a time; "you might be asking" | "Financial planning for every stage of life." | Change the question, pause it, send it on WhatsApp |
| 2 | The questions | – | Hero paragraphs 1 and 2, as the heading and introduction | Choose questions; each joins the message |
| 3 | Her four areas | "What can you help me with?" | "Planning for what matters at every stage." and the four areas with their descriptions | Chosen questions appear under the area they belong to |
| 4 | Working together | "What happens after I message you?" | Her belief and the three steps | – |
| 5 | Licence | "How do I know you're licensed?" | Practice and representative number | Copy the number, open the MAS register |
| 6 | Videos | "Can I hear how you think first?" | "Making sense of financial planning", "Follow me on" | Swipe the row |
| 7 | More questions | "A few more things, before I do." | Answers built from her approved copy (rows 7 to 10 of the table in STORYBOARD-06.md) | Open each |
| 8 | Let's talk | – | "Let's talk", her contact paragraph, email, office, address | Remove questions, add a note, send |

About 9 screens on a laptop (design 06 is about 29). Nothing is tied to the scroll.

## Left empty on purpose

These show on the preview as dashed boxes, so Carine can see where her words go. They must not go live as they
are, and nobody but Carine and Financial Alliance can fill them.

- **How she is paid, and whether a first conversation costs anything.** The question most visitors have and
  the one a page like this is judged on.
- **Which companies' products she can recommend.**
- **Video links, and her YouTube, Instagram, TikTok and Facebook pages** (CONTENT-QUERIES.md section 4).

## Wording that is new (Draft)

For Carine and her firm's compliance team to approve or replace. Everything else is Rebecca's v1, word for word.

- Hero: "If you've just become a parent / just started working / … , you might be asking"; "Ask Carine this";
  "See more questions"; "I'm Carine Zheng, a financial planner in Singapore. Whatever you're asking, that's
  where we start."
- The seven stages: Just started working, Getting married, Buying a home, Starting a family, Caring for
  parents, Thinking about retirement, Reviewing what you have.
- The fourteen questions (two per stage, in the order above):
  "I've just started earning. Where do I even begin?" / "Do I need insurance yet, or can it wait?" /
  "Should we be planning our money together now?" / "What changes financially once we're married?" /
  "Can we afford the home and still save for everything else?" / "If one of us couldn't work, could we still
  keep up with the home?" / "Is what I have still enough, now that there are three of us?" / "How do we start
  planning for our child's education?" / "How do I look after my parents and still plan for myself?" /
  "I'm supporting my parents and my children. Where do I start?" / "When could I realistically stop working?" /
  "Will what I've built last as long as I need it to?" / "I've bought policies over the years. Do they still
  fit?" / "Most of my savings sit in the bank. Is that a plan?"
- "Choose the questions that sound like yours. They become your first message to me."
- The five section headings in the table above.
- Licence: "Check me before you message me." and the two sentences after it (from row 6 of the table in
  STORYBOARD-06.md); "Name on the register"; "Copy number"; "Open the MAS register"; "Paste the number into the
  search box on the MAS site."; "Two more things worth asking any adviser, me included" and its two questions.
- The four questions and answers in section 7.
- Let's talk: "Your first message"; "Add a question"; "Anything you'd like to add (optional)"; "Send to Carine
  on WhatsApp"; "Opens WhatsApp with this message, where you can still change it. Nothing is saved on this
  page."; and the messages it writes: "Hi Carine, I found your website and I'd like to start a conversation." /
  "Hi Carine, I found your website. My question: …" / "Hi Carine, I found your website. I'd like to talk
  about: …"
- Footer: "The questions on this page are examples of where a conversation can start. They are not client
  stories."

## Compliance notes

- **The questions are the visitor's, and the page never answers them.** No figures, products, returns or
  outcomes. Each one leads to a conversation, which is where advice belongs.
- **They are examples, not client stories.** Nobody is quoted and the footer says so. Compliance should
  confirm they read "you might be asking" that way.
- **One question touches on not being able to work** ("If one of us couldn't work…"). Her approved copy names
  income protection, so it stays inside her own subject, but it is the firmest of the fourteen.
- **The link to the MAS register** goes to `eservices.mas.gov.sg/rr` (answered on 15 Dec 2026). Confirm this
  is the page the firm wants linked, and that the name on the register is "Zheng Kaixin Carine".
- **Nothing is stored or sent by the page.** It only opens WhatsApp with text the visitor can read and change.
- **The portrait is her photograph with the backdrop removed.** Nothing else about it was changed. Rights are
  still unconfirmed (CONTENT-QUERIES.md 1.5).

## How it is built

One file, no build step, no library. Its fonts and portrait are in `previews/kit/q/` (about 215 KB together).

- **Two typefaces, two voices.** Fraunces italic is the visitor speaking; Figtree is Carine speaking and every
  control. Both are self-hosted, so nothing is fetched from another site.
- **Seven colours, one family.** Same lightness and strength, only the hue turns. Navy text measures 11:1 or
  better on every one.
- **One list drives everything.** The questions a visitor chooses are held in a single list in the script. The
  tray, the four areas, the note at the end and every WhatsApp link are redrawn from it.
- **Without scripts** the first question shows, the questions are plain links to the note, and the note is an
  ordinary form that opens WhatsApp. **With reduced motion** the question never changes by itself.
- **Counting taps** is wired the same way as design 06 and is off: while `GA_ID` is empty nothing loads and
  nothing is sent. Events: `question_pick`, `message_send` (with where it was pressed and how many questions),
  `register_lookup`, `copy_rep_no`.

Checked on 15 Dec 2026 in Chromium at 390, 820, 1280, 1440 and 1920 px wide: no sideways scroll, no script
errors, keyboard can choose and remove questions, the question pauses, and the message text is correct.
Not yet checked: Safari, Firefox, a real phone, a screen reader.
