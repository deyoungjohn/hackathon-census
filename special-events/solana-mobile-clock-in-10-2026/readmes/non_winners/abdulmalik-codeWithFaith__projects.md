# Project Portfolio — abdulmalik-codeWithFaith

GitHub: https://github.com/abdulmalik-codeWithFaith

Default stack (used across most projects unless noted otherwise): **Next.js · TypeScript · Tailwind CSS · Firebase / Firestore**

---

## 1. TradeBridge
**One-liner:** Africa-focused cross-border commerce platform.
**Problem it solves:** Buying and selling across African borders currently requires trusting a stranger on faith. TradeBridge combines seller verification, local-currency payment, delivery protection, and dispute resolution into a single transaction — e.g. a buyer in Ghana pays in cedis while a Nigerian seller receives naira, with payment held in escrow until delivery is confirmed.
**Stack:** Next.js (App Router) + TypeScript, Tailwind CSS, Firebase Auth (email/password + Google), Firestore + security rules, Firebase Admin SDK (server-only), Flutterwave (payment collection + payouts)

---

## 2. SellCex
**One-liner:** "Trade Crypto. Own Your Assets." — a decentralized exchange (DEX) built from scratch.
**Problem it solves:** Most "DEXs" are Uniswap forks with a new skin. SellCex implements its own AMM core (constant-product pricing, LP tokens, swap/mint/burn logic), Router, and Factory as custom Solidity contracts — giving full control and understanding of the exchange mechanics rather than inheriting someone else's.
**Stack:** Next.js 16 (App Router) + TypeScript, Tailwind CSS, wagmi v2, viem, RainbowKit, Framer Motion, Solidity ^0.8.24, Foundry (forge/cast/anvil)

---

## 3. Baseman
**One-liner:** AI job-matching platform for both job seekers and hirers.
**Problem it solves:** Job seekers don't know if they're a fit before applying, and resumes aren't tailored per role. Baseman scores your fit, tailors your resume per job, and preps you for interviews. Hirers can paste a JD and get a live listing with scored applicants instantly.
**Stack:** Next.js, TypeScript, Tailwind CSS, Prisma, PostgreSQL, Framer Motion

---

## 4. TruckHOS
**One-liner:** Compliant Hours-of-Service (HOS) trip planner for truck drivers.
**Problem it solves:** Truck drivers must plan trips (current location, pickup, dropoff) while staying legally compliant with HOS rules, and generate matching ELD daily log sheets. TruckHOS generates both the route plan and the compliant logs from the same underlying schedule, avoiding mismatched paperwork.
**Stack:** React + Vite + TypeScript (frontend), Django (backend), Maps integration

---

## 5. WayFinder
**One-liner:** AI-powered, hazard-aware navigation for blind and visually impaired users.
**Problem it solves:** Standard navigation apps aren't built for non-visual use or real-time hazard awareness. WayFinder adds hazard detection and puts a caregiver in the loop for extra safety.
**Stack:** Not specified (see repo) — [GitHub](https://github.com/abdulmalik-codeWithFaith/WayFinder)

---

## 6. Pawtrail
**One-liner:** AI-assisted lost & found pet reunification (built for AnimalHack 2026).
**Problem it solves:** Lost/found pet posts are scattered and unstructured, making matching slow and unreliable. Pawtrail turns posts into structured, matchable data with a trust layer so finders can confidently verify the real owner.
**Stack:** Next.js, React, TypeScript, Tailwind CSS, Firebase (Firestore + Storage), Claude (structured-attribute extraction, claim comparison, flyer caption generation)

---

## 7. Matchbook
**One-liner:** "An agent that checks a company's paperwork before anyone gets paid."
**Problem it solves:** Every purchase generates a PO, receipt, and invoice that must match before payment — normally checked manually, line by line. Matchbook auto-compares all three across a batch, auto-approves matches, and routes mismatches to a human reviewer with a plain-language reason. Built for Syndicate by Maximor (Track 2: Autonomous Office of the CFO).
**Stack:** Not specified

---

## 8. GoSafe AI
**One-liner:** AI travel decision-support system for safer, faster, cheaper routes in Nigeria.
**Problem it solves:** Regular map apps just give directions — they don't weigh safety. GoSafe AI compares time, cost, traffic, and safety across multiple route options and gives a plain-language recommendation.
**Stack:** React (CRA) + TypeScript, Tailwind CSS, React Router, Google Gemini (gemini-2.0-flash). Persistence planned via LocalStorage.

---

## 9. Wake Guard
**One-liner:** Browser-based drowsiness watchdog.
**Problem it solves:** Drivers/workers falling asleep at the screen/wheel is dangerous and hard to self-monitor. Wake Guard watches eyes via webcam and fires a persistent alarm if eyes stay closed too long — 100% client-side, no video ever leaves the device.
**Stack:** Next.js 14 (App Router) + TypeScript, Tailwind CSS, face-api.js (TensorFlow.js), Web Audio API

---

## 10. CashFlow Recovery
**One-liner:** AI-powered cash recovery assistant for small businesses.
**Problem it solves:** Tracking overdue invoices isn't the hard part — knowing who to chase first and what to say is. CashFlow Recovery analyzes outstanding payments and tells you who to follow up with, why, and what to say.
**Stack:** Next.js (App Router), TypeScript, Tailwind CSS, Gemini — [GitHub](https://github.com/abdulmalik-codeWithFaith/CashFlow)

---

## 11. Study Buddy (StudyBubby)
**One-liner:** Skill-matching app connecting learners, mentors, and study partners.
**Problem it solves:** Finding the right mentor/study partner based on complementary skills is manual and inefficient. Built on CognoDB (managed graph DB) to model skill relationships natively. Built for the Wexa AI Full Stack Developer Intern take-home.
**Stack:** Neo4j JavaScript driver over Bolt, CognoDB — [GitHub](https://github.com/abdulmalik-codeWithFaith/StudyBubby)

---

## 12. PROOF
**One-liner:** "See it on you. Know before you buy." — AI fashion purchase-confidence platform.
**Problem it solves:** Online shoppers can't tell how clothes will actually look on them. PROOF uses YouCam's Apparel Virtual Try-On to visualize products on the shopper's real photo, then wraps it in AI reasoning to answer "should I buy this?" directly. Built for the YouCam API Skin AI & Apparel VTO Hackathon (Perfect Corp).
**Stack:** Next.js (App Router) + TypeScript, Tailwind CSS + Framer Motion, lucide-react, YouCam Apparel VTO API, Gemini 2.5 Flash (+ template fallback), Unsplash API, Vercel

---

## 13. LearnForge AI
**One-liner:** "Learn it by watching it get built" — turns a learning request into a step-by-step instructional video.
**Problem it solves:** Learners either get a finished answer or a wall of code, with no in-between. LearnForge plans a real project, breaks it into teaching-paced steps, and narrates it like a mentor building alongside you.
**Stack:** Next.js (App Router, fullstack), TypeScript, Tailwind CSS, PostgreSQL (Neon) via Prisma, Auth.js (Google OAuth + email/password), BullMQ + Redis (Upstash), standalone Node.js worker, Gemini 2.5 Flash (planning + structured JSON), Gemini TTS, Remotion (video rendering), Backblaze B2 (signed URLs)

---

## 14. ReachFast AI
**One-liner:** Instant outreach research + first-message drafting.
**Problem it solves:** Cold outreach prep (researching a person + company, then drafting a first message) normally takes real time. ReachFast pulls it together — person, company, drafted message — almost instantly.
**Stack:** Next.js 16 (App Router), React 19, Tailwind CSS v4, Space Grotesk / IBM Plex Sans / IBM Plex Mono fonts. Frontend talks to a separate Express backend for auth + report generation.

---

## 15. CreatorFlow AI
**One-liner:** "AI operating system for content creators."
**Problem it solves:** Creators juggle ChatGPT, Notion, Trello, Canva, YouTube Studio, and editing tutorials across separate tools. CreatorFlow unifies planning, scripting, SEO, and editing analysis into one place.
**Stack:** Next.js (App Router), React (client components, no state library), Gemini 2.5 Flash (server-side API routes), plain CSS design system (no Tailwind), localStorage (demo-scope persistence)

---

## 16. BackGen AI
**One-liner:** AI marketing workspace that turns product photos/videos into full campaigns.
**Problem it solves:** Turning raw product media into platform-ready marketing content (captions, hashtags, CTAs, ideas) is slow manual work. Built for the Backblaze Generative AI Media Hackathon.
**Stack:** Next.js 15, React, TypeScript, Tailwind CSS, Backblaze B2 Cloud Storage, Genblaze SDK, OpenAI / generative AI models

---

## 17. Nexus GPT
**One-liner:** AI-powered collaborative workspace for developer teams.
**Problem it solves:** Engineering teams switch between meeting tools, coding tools, AI assistants, and doc tools constantly. Nexus GPT unifies online meetings, collaborative coding, AI assistance, and automatic meeting documentation.
**Stack:** Next.js (App Router), TypeScript, Tailwind CSS, OpenAI Responses API, GPT-5.6, Firebase (optional), BroadcastChannel, localStorage fallback

---

## 18. DevConnect
**One-liner:** "Where Developers Build Together."
**Problem it solves:** Dev teams need live coding, AI help, and community/collaboration in one surface instead of many disconnected tools.
**Stack:** Not specified

---

## 19. FarmGPT
**One-liner:** AI-powered farming companion.
**Problem it solves:** Farmers lack easy access to expert agricultural knowledge at each stage — pre-planting, cultivation, post-harvest. FarmGPT combines AI, weather intelligence, crop disease detection, soil recommendations, and harvest guidance into one platform.
**Stack:** Next.js, React, TypeScript, Tailwind CSS, Framer Motion · Node.js, Express/NestJS · PostgreSQL + Prisma · OpenAI/Gemini + computer vision + weather + translation APIs · WhatsApp Business API + SMS · Vercel, Railway/Render, Cloudflare

---

## 20. Syntra AI
**One-liner:** "Your AI meeting co-worker."
**Problem it solves:** Teams spend meeting time note-taking instead of executing. Syntra AI joins meetings, understands the conversation, extracts action items, tracks decisions, and generates structured reports automatically.
**Stack:** Next.js, TypeScript, Tailwind CSS, Firebase (Auth, Firestore, Storage, Cloud Functions), Gemini API, Recall.ai, Google Calendar/Meet API, NodeMailer

---

## 21. Nervo
**One-liner:** AI interview coach.
**Problem it solves:** Interview prep is generic and lacks real feedback. Nervo reads your resume, asks realistic questions, and gives instant feedback to help you land the job.
**Stack:** Not specified

---

## 22. Voyage AI
**One-liner:** "Travel Smarter. Spend Less. Arrive Better."
**Problem it solves:** Basic route apps only give directions, not a recommendation. Voyage AI compares transportation options on cost, time, convenience, and preference to recommend the smartest way to travel.
**Stack:** Not specified

---

## 23. Postora
**One-liner:** AI content calendar generator from product media.
**Problem it solves:** Turning product photos/videos into a month of ready-to-post content (captions, hashtags, schedule) is manual and time-consuming. Postora automates the draft, you just approve and it publishes on schedule.
**Stack:** Not specified

---

## 24. BioSabi AI
**One-liner:** "Accelerating Biomedical Discovery with AI."
**Problem it solves:** Researchers spend days combing through papers to find relevant evidence. BioSabi AI analyzes research questions, symptoms, lab reports, and documents to generate structured, evidence-based insights with citations.
**Stack:** Next.js, TypeScript, Tailwind CSS, Gemini AI, PubMed API, ClinicalTrials.gov API (planned), Crossref API (planned), jsPDF

---

## 25. WasteMoney AI
**One-liner:** "Turn Waste Into Wealth."
**Problem it solves:** Companies treat waste purely as a disposal cost. WasteMoney AI recommends profitable recycling/repurposing paths, explains the process, estimates environmental impact, and surfaces learning resources.
**Stack:** Next.js, TypeScript, Tailwind CSS, Gemini AI, image upload & analysis, YouTube embedding, jsPDF

---

## 26. SabiDoc
**One-liner:** AI medical scribe.
**Problem it solves:** Doctors lose time manually typing consultation notes. SabiDoc turns recorded (or uploaded) doctor–patient conversations into structured clinical documentation, ready to download or save.
**Stack:** Next.js, TypeScript, Tailwind CSS, Gemini AI, Gemini Speech-to-Text, jsPDF

---

## 27. TalkDeskAI
**One-liner:** AI sales assistant for website visitor conversion.
**Problem it solves:** Websites lose visitors who never get engaged in real time. TalkDeskAI captures, qualifies, and converts visitors into customers through intelligent chat conversations.
**Stack:** React, Vite, JavaScript/TypeScript, Tailwind CSS

---

## 28. DailyWhy
**One-liner:** "Discover the science behind everyday life."
**Problem it solves:** Traditional STEM learning starts with textbooks, not curiosity. DailyWhy starts from the questions students already have and works backward into the underlying science.
**Stack:** Next.js 14 (App Router), TypeScript, Tailwind CSS, Gemini 2.0 Flash, Google Fonts (Syne + Inter)

---

## 29. FixMate
**One-liner:** Marketplace connecting clients with verified artisans (plumbers, electricians, carpenters, etc.).
**Problem it solves:** Finding trustworthy, verified skilled tradespeople nearby is hard and unstructured. FixMate lets you book verified artisans in minutes.
**Stack:** Not specified — [Live](https://fixmate-jade.vercel.app/)

---

## 30. AmTechy
**One-liner:** AI-powered tech learning platform.
**Problem it solves:** Beginners and career-switchers in tech don't know what to learn next. AmTechy gives personalized recommendations, curated courses, and interactive learning tools.
**Stack:** Not specified — [Live](https://am-techy.vercel.app)

---

## 31. Voxa
**One-liner:** "Speak your language. Be understood in theirs."
**Problem it solves:** Cross-language phone/video calls need an interpreter or typing-based translation. Voxa translates voice live during a call — no typing, no delay, no interpreter.
**Stack:** Not specified

---

## 32. Class5 AI
**One-liner:** All-in-one AI study platform.
**Problem it solves:** Students juggle separate tools for summarizing, explaining, quizzing, group study, and tutoring. Class5 AI combines AI summaries, instant explanations, quiz generation, study groups, and a tutor marketplace in one place.
**Stack:** Not specified

---

## 33. TokenShield 🛡️
**One-liner:** AI-powered Web3 safety platform.
**Problem it solves:** Crypto users have no easy way to vet a token before interacting with it. TokenShield analyzes tokens, detects risks/scams, and helps users make safer trading decisions.
**Stack:** Next.js, React, Tailwind CSS, TypeScript, Gemini 2.5, DexScreener API, Solscan API, GoPlus Security API, Ethers.js / Solana Web3.js, Wallet Adapter / Wagmi

---

## 34. QuickAlert AI
**One-liner:** Real-time AI emergency reporting and hospital dispatch system.
**Problem it solves:** Reporting an emergency and getting it to the right responders fast is slow and manual. Anyone can record a 10-second video; Gemini vision analyzes it, GPS is captured, the video uploads, and the alert dispatches to the nearest verified hospital. Verified hospital responders receive and accept live alerts.
**Stack:** Next.js 16 (App Router, Turbopack), TypeScript, Inline CSS-in-JS, Firebase Firestore (real-time), Firebase Auth, Gemini 2.5 Flash (vision), Cloudinary, Leaflet.js + OpenStreetMap, Nominatim (geocoding)

---

## 35. SkillBridge
**One-liner:** Marketplace for verified tradespeople.
**Problem it solves:** Same core problem as FixMate — finding verified plumbers, electricians, carpenters, mechanics you can trust for quality work.
**Stack:** Not specified — [Live](https://skill-bridge-liard-nine.vercel.app/)

---

## 36. EduBoost AI
**One-liner:** AI study companion for notes.
**Problem it solves:** Turning raw class notes into study material (summaries, quizzes, explanations) is manual. EduBoost automates it and connects students to study groups and mentors.
**Stack:** Not specified

---

## 37. EduFlow
**One-liner:** School management command center for admins, teachers, and parents.
**Problem it solves:** Schools run attendance, fees, results, and parent communication across spreadsheets and disconnected channels. EduFlow unifies real-time attendance tracking, online fee collection, result publishing, and automatic parent updates.
**Stack:** Not specified

---

## Notes
- Projects marked **"Not specified"** default to your standard stack (Next.js, TypeScript, Tailwind CSS, Firebase/Firestore) unless you confirm otherwise — update as needed.
- You mentioned 50+ projects total; this covers the ones pasted above. Send the rest in another batch and I'll append them in the same format.