# Hogwarts Integrated Management System (HIMS)

## Functional and Architectural Design Document

Version: 1.0

---

# 1. Introduction

HIMS (Hogwarts Integrated Management System) is a web-based platform designed to manage the academic, administrative, disciplinary, and extracurricular operations of Hogwarts School of Witchcraft and Wizardry.

The system aims to faithfully represent the organization described in the Harry Potter novels while providing modern management, reporting, and analytics capabilities.

Technology Stack:

- Python 3.13+
- Django 5+
- PostgreSQL
- Customized AdminLTE 4
- HTMX
- Bootstrap 5
- Chart.js
- Redis
- Celery

Architecture:

- Domain-Driven Design (DDD)
- Clean Architecture
- Modular Monolith

---

# 2. Objectives

## General Objective

Provide a centralized platform for managing all educational, administrative, and student-related processes at Hogwarts.

## Specific Objectives

- Manage students and professors.
- Manage Hogwarts Houses.
- Manage the House Point System.
- Administer O.W.L. and N.E.W.T. examinations.
- Manage the library and Restricted Section.
- Manage Quidditch competitions.
- Support Owl Post communications.
- Manage events and ceremonies.
- Deliver an immersive Hogwarts-inspired experience.

---

# 3. Public Portal

## Landing Page

Route:

```text
/
```

Purpose:

Present Hogwarts to prospective students, families, and visitors.

---

## Sections

### Hero Section

- Hogwarts Castle image
- Hogwarts crest
- Introductory statement

Buttons:

- Explore Hogwarts
- Admissions
- Sign In

---

### School History

Information about:

- Hogwarts Foundation
- The Four Founders
- Wizarding Traditions

---

### Hogwarts Houses

Presentation of:

- Gryffindor
- Hufflepuff
- Ravenclaw
- Slytherin

---

### Academic Life

Highlights:

- Subjects
- Library
- O.W.L.s
- N.E.W.T.s

---

### Sports

- Quidditch
- House Cup

---

### News and Announcements

Latest events and institutional news.

---

### Footer

- Contact Information
- School History
- Legal Notice

---

# 4. Authentication System

## Login

Authentication Methods:

- Username and Password
- Institutional Email

---

## Password Recovery

Process:

1. Recovery request
2. Identity verification
3. Temporary token generation
4. Password reset

---

## Access Control

Based on:

RBAC (Role-Based Access Control)

---

# 5. User Roles

## Headmaster / Headmistress

Full system administration.

---

## Deputy Headmaster / Deputy Headmistress

Academic and operational administration.

---

## Professor

Academic and disciplinary management.

---

## Head of House

Management of a specific House.

---

## Prefect

Student disciplinary reporting.

---

## Head Boy / Head Girl

Student leadership representation.

---

## Librarian

Library administration.

---

## Caretaker

Facilities and operational management.

---

## School Nurse / Healer

Medical services management.

---

## Quidditch Captain

Sports management.

---

## Quidditch Player

Sports participation.

---

## Student

Academic participation and information access.

---

# 6. Visual Design

## Design Philosophy

The platform should feel like an official Hogwarts administrative system.

Inspirations:

- Hogwarts Castle
- The Great Hall
- Hogwarts Library
- Ministry of Magic archives
- Ancient wizarding documents

---

## AdminLTE Customization

A custom theme will be developed:

```text
hogwarts-theme
```

---

## Typography

Headings:

- Cinzel

Body Text:

- Inter

---

## Color Palette

### Gryffindor

- Deep Red
- Gold

### Ravenclaw

- Dark Blue
- Bronze

### Hufflepuff

- Yellow
- Black

### Slytherin

- Emerald Green
- Silver

---

# 7. Layouts

## Public Layout

Used for:

- Landing Page
- Admissions
- Login
- Password Recovery

---

## Administrative Layout

Used by:

- Headmaster
- Deputy Headmaster

---

## Academic Layout

Used by:

- Professors
- Heads of House

---

## Student Layout

Used by:

- Students
- Prefects
- Head Boy / Head Girl

---

# 8. Main Functional Modules

## Student Management

Information includes:

- Personal information
- House
- Academic year
- Wand
- Pet
- Academic history

---

## Professor Management

Includes:

- Subjects taught
- House affiliation
- Teaching schedules

---

## House Management

Includes:

- Students
- Prefects
- Head of House
- House points
- Historical performance

---

## House Point Management

Records:

- Awarding professor
- Reason
- Point value
- Date and time

---

# 9. Academic System

## Core Subjects

- Transfiguration
- Charms
- Potions
- Herbology
- Astronomy
- History of Magic
- Defence Against the Dark Arts

---

## Elective Subjects

- Arithmancy
- Ancient Runes
- Muggle Studies
- Divination
- Care of Magical Creatures

---

# 10. O.W.L. Examination System

## O.W.L.

Ordinary Wizarding Levels.

Students take O.W.L.s at the end of Fifth Year.

---

## Purpose

Determine whether students have acquired the required knowledge and skills to proceed to advanced-level magical studies.

Many advanced classes require minimum O.W.L. grades before enrollment.

Example:

Advanced Transfiguration may require:

```text
E (Exceeds Expectations) or higher
```

---

## Examination Structure

Each examination typically includes:

### Written Examination

Evaluates:

- Theory
- Concepts
- Magical principles
- Historical knowledge

---

### Practical Examination

Evaluates:

- Spellcasting
- Potion brewing
- Magical execution
- Problem solving

---

## Official Grading Scale

### O - Outstanding

Exceptional mastery.

The student demonstrates near-perfect understanding and execution.

Suggested Academic Equivalent:

```text
95 - 100
```

---

### E - Exceeds Expectations

Very high performance.

The student performs beyond standard requirements.

Suggested Academic Equivalent:

```text
85 - 94
```

---

### A - Acceptable

Satisfactory performance.

The student demonstrates basic competency.

Suggested Academic Equivalent:

```text
70 - 84
```

---

### P - Poor

Below expected level.

The student shows significant weaknesses.

Suggested Academic Equivalent:

```text
60 - 69
```

---

### D - Dreadful

Unsatisfactory performance.

The student lacks fundamental competency.

Suggested Academic Equivalent:

```text
40 - 59
```

---

### T - Troll

Complete failure.

The student demonstrates little to no mastery of the subject.

Suggested Academic Equivalent:

```text
0 - 39
```

---

## O.W.L. Dashboard

Visualizations:

- House rankings
- Subject performance
- Grade distribution
- Historical trends
- Pass and fail percentages

---

# 11. N.E.W.T. Examination System

## N.E.W.T.

Nastily Exhausting Wizarding Tests.

Taken at the end of Seventh Year.

---

## Purpose

Certify mastery of advanced magical education.

N.E.W.T.s serve as the primary qualification for advanced careers within the wizarding world.

---

## Career Path Requirements

### Auror

Commonly requires:

- Defence Against the Dark Arts
- Transfiguration
- Charms

with outstanding results.

---

### Healer

Typically requires:

- Potions
- Herbology
- Defence Against the Dark Arts

---

### Professor

Requires advanced mastery of a subject area.

---

## Difficulty Level

N.E.W.T.s are significantly harder than O.W.L.s.

They assess:

- Advanced magical knowledge
- Analytical reasoning
- Practical application
- Professional readiness
- Real-world magical scenarios

---

## Grading Scale

The same grading system applies:

- Outstanding (O)
- Exceeds Expectations (E)
- Acceptable (A)
- Poor (P)
- Dreadful (D)
- Troll (T)

However, the level of difficulty and expectations are considerably higher.

---

## Professional Certification

The system will generate:

- Academic transcripts
- Achievement certificates
- Career recommendations
- Qualification reports

---

## N.E.W.T. Dashboard

Key Indicators:

- Graduation rates
- House rankings
- Most challenging subjects
- Career eligibility recommendations
- Historical comparisons

---

# 12. Library Module

## Catalog

Categories:

- Spell Books
- Potions
- Magical Creatures
- History
- Herbology
- Academic Research

---

## Restricted Section

Requires approval from an authorized professor.

---

## Loan Management

Book states:

- Available
- Loaned
- Reserved
- Overdue

---

# 13. Owl Post System

Official internal messaging system.

---

## Message Types

- Academic
- Administrative
- Family Correspondence
- Library Notifications
- Disciplinary Notices

---

## Functions

- Send
- Receive
- Archive
- Search

---

# 14. Admissions Module

## Applicants

Initial registration of prospective students.

---

## Acceptance Letters

Automatic generation of Hogwarts admission letters.

Inspired by the official Hogwarts acceptance letters.

---

## Admission Status

- Pending
- Sent
- Accepted
- Rejected

---

# 15. Caretaker Module

Inspired by Argus Filch.

---

## Responsibilities

- Hallway patrols
- Lost and Found
- Incident reporting
- Restricted area monitoring

---

# 16. Hospital Wing Module

Inspired by Madam Pomfrey.

---

## Medical Management

- Treatments
- Hospital admissions
- Magical injuries
- Curses and recovery

---

# 17. Quidditch Module

## House Teams

- Gryffindor
- Hufflepuff
- Ravenclaw
- Slytherin

---

## Positions

- Seeker
- Keeper
- Beater
- Chaser

---

## Competitions

Quidditch Cup Management.

---

## Statistics

- Goals scored
- Snitch captures
- Matches played
- Wins and losses

---

# 18. House Cup Module

The primary school-wide competition.

Visual Representation:

- Rubies (Gryffindor)
- Diamonds (Hufflepuff)
- Sapphires (Ravenclaw)
- Emeralds (Slytherin)

Displayed through magical digital hourglasses inspired by the books.

---

# 19. Reporting Module

## Academic Reports

- Student performance
- Subject performance
- O.W.L. results
- N.E.W.T. results

---

## Sports Reports

- Quidditch statistics
- Team performance

---

## Discipline Reports

- Incidents
- Detentions
- House point deductions

---

## Library Reports

- Loans
- Overdue materials
- Restricted Section activity

---

# 20. Django Applications

```text
core
accounts
students
professors
houses
academics
owls
newts
library
owl_post
admissions
discipline
concierge
hospital_wing
quidditch
events
awards
reports
dashboard
notifications
```

---

# 21. MVP Scope

Phase 1

✅ Authentication  
✅ Roles and Permissions  
✅ Students  
✅ Professors  
✅ Houses  
✅ House Points System  
✅ O.W.L. Examinations  
✅ N.E.W.T. Examinations  
✅ Library  
✅ Owl Post  
✅ Admissions  
✅ Quidditch  
✅ Main Dashboards

---

Phase 2

✅ Hospital Wing  
✅ Caretaker Module  
✅ Common Rooms  
✅ Awards and Recognition  
✅ Events and Ceremonies

---

Phase 3

✅ Advanced Analytics  
✅ Mobile Application API  
✅ AI-Powered Academic Assistant  
✅ Career Recommendation Engine Based on N.E.W.T. Results