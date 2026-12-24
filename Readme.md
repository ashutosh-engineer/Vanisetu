# VaniSetu

**AI-powered regional language voice bridge for families**

VaniSetu helps busy students and working professionals stay close to their parents and grandparents through simple, low-friction voice communication.

Built for the **Sarvam Year-End Hackathon**, Track 6: **Call Family More**.

[![Live Demo](https://img.shields.io/badge/Live-Demo-2563EB?style=for-the-badge)](LIVE_DEMO_URL)
[![Demo Video](https://img.shields.io/badge/Watch-Demo%20Video-E11D48?style=for-the-badge)](DEMO_VIDEO_URL)

> Replace `LIVE_DEMO_URL` and `DEMO_VIDEO_URL` with the deployed application and recorded demo links.

---

## Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Live Demo](#live-demo)
- [Demo Video](#demo-video)
- [The Problem](#the-problem)
- [The Solution](#the-solution)
- [Key Features](#key-features)
- [Sarvam Services](#sarvam-services)
- [How It Works](#how-it-works)
- [Priority Levels](#priority-levels)
- [Author](#author)
- [Support](#support)

---

## Overview

Many people cannot call their family regularly because of exams, work, or busy schedules. The problem is even harder when parents and grandparents are comfortable with a regional language but are not comfortable using a new application.

VaniSetu is designed to remove this friction. It can accept, translate, analyze, summarize, and deliver family conversations using natural Indian languages.

The goal is simple:

> Make one family check-in feel personal, useful, and easy, even when everyone is busy.

---

## Tech Stack

| Area | Technology |
| --- | --- |
| Backend | Python, Flask |
| Database | MySQL |
| Frontend | HTML, CSS, JavaScript |
| User Interface | React |
| AI Services | Sarvam Voice Agents, Sarvam Translate, Sarvam Prism, and Sarvam 105B |

---

## Live Demo

The live browser demonstration allows users to try the voice workflow directly without telecom setup.

[Open the Live Demo](LIVE_DEMO_URL)

Before the demo link is available, the application can be opened locally from the Flask development server.

---

## Demo Video

[Watch the VaniSetu Demo](DEMO_VIDEO_URL)

The demo video should show the complete family check-in flow, live regional language handling, priority analysis, and the 30-second family digest.

---

## The Problem

Students and working professionals often delay calls to their families for several reasons:

- Exams or work keep them occupied for several days.
- Parents speak a regional language while the user is comfortable in Hindi or English.
- Time zones and schedules do not match.
- A small concern can get missed during a short call.
- Traditional communication apps require typing or learning a new interface.

Many families also hide their real concerns in polite phrases. For example, a parent may say, "Sab theek hai," even while asking repeatedly when their child is coming home.

---

## The Solution

VaniSetu is an AI-supported family communication system that creates a simple voice bridge between family members.

It supports:

- Regional and code-mixed voice conversations.
- Speech-to-text conversion.
- Text-to-speech output.
- Translation between the user's language and the parent's language.
- Conversation summaries.
- Health and emotional priority analysis.
- Follow-up questions and call preparation.

The family should not need to download an application or type messages. A voice-based check-in makes the experience natural and accessible.

---

## Key Features

### Regional Check-In Calls

VaniSetu can conduct warm, natural check-in calls in regional Indian languages such as Hindi, Gujarati, Marathi, and Tamil.

It supports code-mixed speech, including phrases such as "Beta BP check karwaya tha, normal hai."

### 30-Second Family Digest

After a call, VaniSetu creates a short summary with:

- Health updates
- Mood
- Important information
- Suggested follow-up items

The digest is short enough for busy users to read in seconds.

### Call Priority Score

VaniSetu analyzes the conversation and provides a probabilistic priority score from 0 to 100.

The score can help identify:

- Health concerns
- Emotional concerns
- Routine updates

### Async Voice-Note Bridge

A user can record a short voice note in Hindi, Hinglish, or English. VaniSetu translates it into the parent's preferred regional language and delivers it using natural speech.

### Live Browser Call Simulator

The browser can act as a demo communication interface. Judges or users can speak through a microphone and see:

- Live transcription
- Translation
- Priority score
- A concise family digest

This avoids telecom setup and makes the product easy to demonstrate.

### Hidden Subtext Detection

VaniSetu compares direct words with possible emotional subtext.

Example:

| Direct words | Possible subtext | Priority |
| --- | --- | --- |
| "Sab badhiya hai" | The parent mentioned a health concern indirectly and asked twice about an upcoming visit | Emotional |

This feature is intended to suggest context, not replace human judgment.

### Contextual Family Memory

Important family context can be stored across calls. This allows VaniSetu to remember details such as:

- Previous health concerns
- Doctor visits
- Routine updates
- Upcoming family events

The next conversation can use this context to ask better follow-up questions.

### Call Preparation Card

Before a call, users can see a quick preparation card containing:

- The latest updates
- One important health question
- One suggested topic for conversation

This helps avoid awkward pauses and makes the call more meaningful.

### Sibling Sync

A short family digest can be shared with siblings so that responsibilities are divided clearly.

Example: "Mummy asked about the electricity bill. I called and handled it. Please call her this evening."

---

## Sarvam Services

VaniSetu uses the following Sarvam services.

| Sarvam Service | Purpose |
| --- | --- |
| **Saaras STT** | Converts spoken Indian languages and code-mixed speech into text |
| **Bulbul TTS** | Converts text into natural regional-language speech |
| **Mayura Translate** | Translates messages between the user's language and the family member's language |
| **Sarvam Prism** | Analyzes transcripts and provides sentiment, urgency, and priority context |
| **Sarvam 105B** | Creates empathetic summaries, follow-up questions, and conversation starters |

---

## How It Works

1. The user or parent speaks in their preferred language.
2. Sarvam speech recognition converts the audio into text.
3. Sarvam services analyze language, sentiment, and intent.
4. Important health, mood, and routine information is identified.
5. VaniSetu creates a priority score and conversation digest.
6. The system can translate and send a natural voice response.
7. Context is saved for future calls and follow-ups.

```text
Audio
  -> Speech-to-Text
  -> Translation
  -> Sentiment and Priority Analysis
  -> Family Digest
  -> Regional Text-to-Speech
  -> Voice Response
```

---

## Priority Levels

| Level | Typical Meaning |
| --- | --- |
| **Green** | Routine update or normal conversation |
| **Amber** | Emotional concern or information that needs follow-up |
| **Red** | Strong health or urgent concern |

A red result should trigger a clear alert on the dashboard. Where applicable, the system may notify a family member through email or a messaging webhook.

VaniSetu provides decision support only. It must not be treated as a medical diagnosis system.

---

## Author

**Ashutosh Singh**

- Email: [ashutoshsingh6376@gmail.com](mailto:ashutoshsingh6376@gmail.com)
- LinkedIn: [Ashutosh Singh](https://www.linkedin.com/in/ashutosh-singh-7945812b2/)
- GitHub: [ashutosh-engineer](https://github.com/ashutosh-engineer)

---

## Support
If you find VaniSetu useful or interesting, please give the repository a star.
