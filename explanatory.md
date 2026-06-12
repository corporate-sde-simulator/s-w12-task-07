# Beginner Explanatory Guide: OPS-405: Write Incident Postmortem

> **Task Type**: Maintenance Task  
> **Domain/Focus**: Documentation and Incident Analysis

---

## 1. The Goal (In-Depth Beginner Explanation)

### The Core Problem
In software development, incidents can occur that disrupt the normal functioning of applications. One such incident is the "DB connection pool exhaustion," which means that the database could not handle any more connections because it had reached its limit. This situation can lead to application downtime, user frustration, and potential data loss. The goal of this task is to create a postmortem report that analyzes this incident, identifies its root cause, and outlines steps to prevent it from happening again.

Currently, the application lacks a formal documentation process for incidents, which means that lessons learned from past issues are not captured. This can lead to repeated mistakes and a lack of accountability. By writing a detailed postmortem report, we can ensure that the team understands what went wrong, how it was resolved, and what actions need to be taken to improve the system. This is crucial for maintaining the reliability and performance of the application, ultimately enhancing user satisfaction.

### Jargon Buster (Key Terms Explained)
* **Postmortem**: A postmortem is a retrospective analysis conducted after an incident to understand what happened, why it happened, and how to prevent it in the future. For example, after a server outage, a team might hold a postmortem meeting to discuss the timeline of events and identify areas for improvement.
  
* **DB Connection Pool**: A database connection pool is a cache of database connections maintained so that connections can be reused when needed, rather than created anew each time. This improves performance by reducing the overhead of establishing connections. For instance, if an application needs to access the database frequently, having a pool allows it to quickly grab an existing connection instead of waiting to create a new one.

* **Root Cause Analysis**: This is a method used to identify the fundamental reason for a problem. It involves asking "why" multiple times until the underlying issue is uncovered. For example, if a website crashes, root cause analysis might reveal that the crash was due to a memory leak in the code, which was caused by improper handling of user sessions.

* **Action Items**: These are specific tasks that need to be completed to address issues identified in the postmortem. Each action item should have an owner (the person responsible for completing it) and a due date. For example, if the postmortem identifies that the database needs to be optimized, an action item might be to assign a developer to analyze the database performance by next week.

### Expected Outcome
After completing the postmortem report, the system should have a clear and documented understanding of the DB connection pool exhaustion incident. 

**Before**: There is no formal documentation of the incident, leading to confusion and potential repetition of mistakes.

**After**: The postmortem report is completed, detailing the timeline of events, the root cause of the incident, and actionable steps to prevent future occurrences. This report will serve as a reference for the team and help improve the overall reliability of the application.

---

## 2. Related Coding Concepts & Syntax (50% Theory, 50% Practice)

### Concept 1: Markdown for Documentation
#### 📘 Theoretical Overview (50%)
* **Why it exists**: Markdown is a lightweight markup language that allows you to format text easily. It is widely used for documentation because it is simple to write and read, making it accessible for both technical and non-technical users. Without Markdown, creating structured documents would require more complex tools, which can be cumbersome and less collaborative.

* **Key Mechanisms**: Markdown uses plain text formatting syntax to create headers, lists, links, and other elements. For example, using `#` creates a header, while `*` or `-` can create bullet points. This simplicity allows for quick edits and easy conversion to HTML for web display.

#### 💻 Syntax & Practical Examples (50%)
* **Language Syntax**:
  ```markdown
  # This is a Header 1
  ## This is a Header 2
  - This is a bullet point
  - Another bullet point
  [This is a link](http://example.com)
  ```

* **Real-World Application**:
  ```markdown
  # Incident Postmortem Report
  ## Incident Overview
  - **Date**: 2023-10-01
  - **Incident**: DB Connection Pool Exhaustion
  ## Timeline
  - 14:00: Incident began
  - 14:30: Issue identified
  - 15:00: Issue resolved
  ```

---

## 3. Step-by-Step Logic & Walkthrough

1. **Step 1: Locate and Analyze the Target File**
   * Navigate to the `s-w12-task-07` folder and locate the `TICKET.md` file. This file contains the instructions for writing the postmortem.
   * Open the `postmortem_template.md` file located in the `src` folder. This template will guide you in structuring your report.

2. **Step 2: Input Verification & Validation**
   * Review the provided data in the `TICKET.md` file. Ensure you understand the incident details, including the timeline and root cause.
   * Check for any existing notes or comments that might provide additional context about the incident.

3. **Step 3: Core Implementation / Modification**
   * Fill in the `TODO` sections of the `postmortem_template.md` file. Start with the incident overview, then detail the timeline, root cause, action items, and lessons learned.
   * Ensure that each section is clear and concise, using Markdown formatting for readability.

4. **Step 4: Output Verification & Testing**
   * Once the postmortem is completed, save the file and run the tests in `test_postmortem.py` to verify that all criteria are met.
   * Check for any assertions that fail, indicating that you need to revisit your postmortem report to fill in missing information.

---

## 4. Detailed Walkthrough of Test Cases

### Test Case 1: Standard / Success Case
* **Description**: This test checks that all TODO items in the postmortem report have been filled in.
* **Inputs**:
  ```json
  {
    "postmortem": "Complete postmortem report with no TODOs"
  }
  ```
* **Step-by-Step Execution Trace**:
  1. The test reads the content of the postmortem report.
  2. It counts the occurrences of the word "TODO."
  3. If the count is zero, the test passes; otherwise, it fails, indicating that there are still items to complete.
* **Expected Output**: The test should pass, confirming that there are no remaining TODO items.

### Test Case 2: Edge Case / Validation Fail
* **Description**: This test checks that the postmortem report contains at least three action items.
* **Inputs**:
  ```json
  {
    "postmortem": "Postmortem report with fewer than three action items"
  }
  ```
* **Step-by-Step Execution Trace**:
  1. The test reads the content of the postmortem report.
  2. It searches for lines that represent action items.
  3. If fewer than three valid action items are found, the test fails.
* **Expected Output**: The test should fail, indicating that the report does not meet the requirement for action items.