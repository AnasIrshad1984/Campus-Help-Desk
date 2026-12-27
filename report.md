# Campus Computer Lab Help Desk

**Name:** Anas Irshad Bhatti

## 1\. Design and choices

The project provides a simple help desk webpage and supporting tools for managing campus computer-lab devices and estimating backups. The webpage uses HTML with a separate CSS stylesheet. It explains how students can report a device problem. It is served locally with `python -m http.server 8000`.

## 2\. Browser requests

The webpage (`index.html`) and stylesheet (`styles.css`) returned HTTP **200**. A request for a deliberately missing resource returned HTTP **404**. A 404 does not mean the server is down: the server responded, but the requested resource was not found. The browser initially returned 304 for a cached copy; after disabling the browser cache and reloading, the request returned 200.

## 3\. Data cleaning and SQL results

The raw CSV contained extra spaces, inconsistent capitalization, a missing status, and a repeated device ID. Spaces were removed and device types/statuses were standardized. The complete D203 record (`Printer`, `Repair`) was retained; the incomplete duplicate D203 row was removed. The cleaned database contains six records with six unique IDs.

The three SQL queries returned:

1. **Devices needing repair:** D203 (Printer, Lab A) and D206 (Desktop, Bilal).
2. **Count by device type:** Desktop 2, Laptop 2, Printer 1, Router 1.
3. **Active devices:** D201 (Laptop, Ali), D202 (Desktop, Sara), and D204 (Laptop, Hina).

## 4\. Backup estimator tests

The program validates positive numeric ranges, collects file sizes with a loop, totals the sizes, converts MB to GB using 1024 MB = 1 GB, and estimates transfer time using `(total MB × 8) ÷ speed in Mbps`.

|Test|Input|Predicted result|Actual result|
|-|-|-|-|
|Normal case|2 files: 100 MB and 200 MB; 1 GB available; 100 Mbps|300 MB (about 0.29 GB); 24 seconds; FITS; about 0.71 GB remains|300 MB (0.29 GB); 24 seconds (0.4 minutes); FITS; 0.71 GB remains; category: short.|
|Invalid input|Enter 0 files, then 1; 1 GB available; 100 Mbps; file size 200 MB|0 is rejected; program accepts 1; 200 MB; 16 seconds; FITS; 0.80 GB remains|0 was rejected; the program continued with 1 file and reported 200 MB, 0.20 GB, 16 seconds (0.27 minutes), FITS, and 0.80 GB remaining.|

The additional feature is a low-storage warning when 10% or less of the available storage will remain after the backup.

## 5\. Cloud and virtual machine plan

The working CSV files, database, and Python program remain on the local computer for development. Backup copies of the cleaned CSV and database can be stored in Google Drive, a **SaaS** service. Ubuntu Linux can be tested inside a locally run VirtualBox virtual machine to keep experiments separate from Windows. VirtualBox is locally installed virtualization software, not a hosted cloud service, so IaaS/PaaS/SaaS does not apply to it.

A fictional backup note was shared through Google Drive with Viewer access, then that access was removed.

|Risk|Mitigation|
|-|-|
|Unauthorized access to cloud files|Restrict sharing and use Viewer permissions.|
|Accidental data loss|Keep local and cloud backup copies.|
|Unsafe software or commands|Test inside an isolated VM and use snapshots.|

## 6\. Problem faced and improvement

During browser testing, the page initially returned HTTP 304 because the browser reused a cached copy. Disabling the browser cache and reloading produced a fresh 200 response. A future improvement would be to add a searchable device list or a structured device-report form.

## Git and GitHub workflow

The project was recorded in the `Campus-Help-Desk` GitHub repository with three meaningful initial commits for the webpage, device database/queries, and backup estimator/documentation. The backup estimator was then updated on the separate `feature/backup-time-category` branch. Pull Request #1 received a classmate's review comment; I responded and merged the pull request into `main`.

**Repository:** https://github.com/AnasIrshad1984/Campus-Help-Desk  
**Pull Request:** https://github.com/AnasIrshad1984/Campus-Help-Desk/pull/1

