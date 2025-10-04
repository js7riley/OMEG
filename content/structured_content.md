# OMEGAMON on z/OS - Comprehensive Content Specification
================================================================================

**Document Purpose:** Complete content specification for OMEGAMON on z/OS website
**Target Audience:** Systems Programmers
**Focus Areas:** Installation, Customization, Deployment, Maintenance, Diagnostics
**Special Emphasis:** Multi-tenancy (148 mentions in source PDF)
**Generation Date:** Fri Oct 03 2025

================================================================================

## Table of Contents

1. [Website Structure and Navigation](#website-structure)
2. [Branding and Visual Identity](#branding)
3. [Homepage Content](#homepage)
4. [Installation Section](#installation)
5. [Customization Section](#customization)
6. [Deployment Section](#deployment)
7. [Maintenance Section](#maintenance)
8. [Diagnostics Section](#diagnostics)
9. [Multi-Tenancy Section](#multi-tenancy)
10. [Resources and References](#resources)
11. [Interactive Elements](#interactive-elements)
12. [Multimedia Integration](#multimedia)

================================================================================

## 1. Website Structure and Navigation {#website-structure}

### Navigation Menu Structure

**Primary Navigation:**
- Home
- Installation
- Customization
- Deployment
- Maintenance
- Diagnostics
- Multi-Tenancy
- Resources

**Navigation Behavior:**
- Single-page application with smooth scrolling to sections
- Sticky navigation bar that remains visible during scroll
- Active section highlighting in navigation
- Mobile-responsive hamburger menu for smaller screens

================================================================================

## 2. Branding and Visual Identity {#branding}

### Logo Placement
**Owl Logo:**
- Position: Top-left corner of navigation bar
- Size: 40-50px height
- Behavior: Clickable, returns to top of page

### Author Attribution
**zSYSPROG Attribution:**
- Position: Footer section
- Text: "Created by zSYSPROG - Systems Programming Excellence"
- Style: Discreet, professional typography

### Color Scheme
**Recommended Technical/Enterprise Theme:**
- Primary: IBM Blue (#0062FF or similar)
- Secondary: Dark Gray (#2D2D2D)
- Accent: Light Blue (#4589FF)
- Background: White (#FFFFFF) with light gray sections (#F4F4F4)
- Text: Dark Gray (#161616) for readability

================================================================================

## 3. Homepage Content {#homepage}

### Hero Section

**Headline:**
"OMEGAMON on z/OS: Complete Systems Programming Guide"

**Subheadline:**
"Master installation, customization, deployment, maintenance, and diagnostics of OMEGAMON monitoring tools from a Systems Programmer perspective"

**Hero Image Placement:**
- Image URL: https://www.ibm.com/content/dam/connectedassets-adobe-cms/worldwide-content/creative-assets/s-migr/ul/g/6c/c7/omegamon-for-zos-leadspace.component.xl.ts=1713445262450.png/content/adobe-cms/us/en/products/z-omegamon-ai-zos/_jcr_content/root/leadspace_container/leadspace
- Description: Official IBM product image for OMEGAMON AI for z/OS

### Introduction

**Content:**

Overview of OMEGAMON multi-tenancy................................................................. 1
OMEGAMON multi-tenancy concepts and architecture............................................................................. 1
OMEGAMON multi-tenancy user types....................................................................................................... 2
OMEGAMON multi-tenancy terminology.....................................................................................................3

### Quick Navigation Cards

**Five Main Topic Cards:**

1. **Installation**
   - Icon: Download/Install symbol
   - Description: Step-by-step installation procedures using Configuration Manager
   - Link: #installation

2. **Customization**
   - Icon: Settings/Gear symbol
   - Description: Configuration parameters, RACF security, and environment customization
   - Link: #customization

3. **Deployment**
   - Icon: Rocket/Deploy symbol
   - Description: Deployment strategies, architecture planning, and best practices
   - Link: #deployment

4. **Maintenance**
   - Icon: Wrench/Tools symbol
   - Description: Ongoing maintenance, updates, and system health monitoring
   - Link: #maintenance

5. **Diagnostics**
   - Icon: Magnifying glass/Debug symbol
   - Description: Troubleshooting procedures, trace configuration, and problem resolution
   - Link: #diagnostics

================================================================================

## 4. Installation Section {#installation}

### Section Overview
Complete installation procedures for OMEGAMON on z/OS, focusing on Configuration Manager approach.

### Installation Content

Installation........................................................................................................... 5

### Related Documentation Links

**11. IBM Program Directory for OMEGAMON z/OS**
- URL: https://www.ibm.com/docs/en/SS2JNN_5.5.1/I1322076.pdf
- Description: 44-page official program directory for system programmers

**12. OMEGAMON Installation and Configuration Guide**
- URL: https://www.ibm.com/docs/en/om-shared?topic=omegamon-installation-configuration
- Description: Step-by-step installation and configuration instructions

**24. IBM Z OMEGAMON Monitor Planning and Configuration Guide (PDF)**
- URL: https://www.ibm.com/docs/en/SSPS7L_5.6.0/omzmon560_planandconfig.pdf
- Description: Planning and configuration guide for IBM Z OMEGAMON Monitor version 5.6

### Video Resources

**1. 3N IBM Z Configuration Manager – Installing OMEGAMON**
- URL: https://www.youtube.com/watch?v=6tMZrXbONcM
- Duration: 44:48
- Description: Comprehensive demonstration of installing OMEGAMON in less than 30 minutes using IBM Z Configuration Manager
- **Embed Recommendation:** Yes - High priority installation video

**2. Partner Feature: IBM Z Monitoring Configuration Manager**
- URL: https://www.youtube.com/watch?v=FnsYKgxs7h0
- Duration: 11:53
- Description: Live demonstration of IBM Z Monitoring Configuration Manager for OMEGAMON deployments
- **Embed Recommendation:** Yes - High priority installation video

### Graphics and Screenshots

**12. Configuration Manager Output - EXCLRPT Report**
- URL: https://dw1.s81c.com//IMWUC/MessageImages/51e0cd95819b4f48b99032ebb57cf0cf.png
- Usage: Configuration documentation, troubleshooting guides

**13. Configuration Manager Output - Additional View**
- URL: https://dw1.s81c.com//IMWUC/MessageImages/906f18ff74d94b5c8409d5661a9f4a19.png
- Usage: Configuration analysis documentation

**24. Configuration Manager Installation Video Thumbnail**
- URL: https://i.ytimg.com/vi/6tMZrXbONcM/maxresdefault.jpg
- Usage: Installation documentation, video embedding

================================================================================

## 5. Customization Section {#customization}

### Section Overview
**Note:** Customization is the most prominent topic with 225 mentions in source documentation.

This section covers:
- Configuration parameters
- RACF security integration
- Managed Systems Lists (MSL)
- Tenant definitions
- Workspace customization
- Enhanced 3270 UI configuration

### Configuration Content

Configuration ........................................................................................................ 7
Defining  a Managed Systems List (MSL)......................................................................................................7
Creating an MSL using TEP.....................................................................................................................8
Creating tenant definitions .......................................................................................................................... 9
Creating tenant definitions  in PDS members...................................................................................... 10
Creating tenant definitions  in RACF.....................................................................................................12
Setting the location of the tenant definitions ...................................................................................... 16
Enabling multi-tenancy mode................................................................................................................... 18

### Subsection: RACF Security Configuration

**Content Topics:**
- Enabling RACF security for OMEGAMON
- RACF control authority configuration
- VSAM file access security
- KOMRACFX exit routine customization
- RTE_SECURITY_CLASS parameter

**RACF Documentation Links:**

- [14. Securing OMEGAMON with RACF](https://www.ibm.com/docs/en/omegamon-for-zos/5.3.0?topic=omegamon-securing-racf)
- [15. Enabling RACF Security for OMEGAMON MVS](https://www.ibm.com/docs/en/omegamon-for-zos/5.3.0?topic=mvs-enabling-racf-security)
- [16. OMEGAMON 3270 Classic Interface Security](https://www.ibm.com/docs/en/om-shared?topic=enable-omegamon-3270-classic-interface-security)

### Subsection: Managed Systems Lists (MSL)

**Content Topics:**
- MSL concepts and purpose
- Creating MSL using TEP
- MSL configuration for multi-tenancy
- Best practices for MSL management

### Video Resources

**1. 3N IBM Z Configuration Manager – Installing OMEGAMON**
- URL: https://www.youtube.com/watch?v=6tMZrXbONcM
- Duration: 44:48
- **Embed Recommendation:** Yes

**2. Partner Feature: IBM Z Monitoring Configuration Manager**
- URL: https://www.youtube.com/watch?v=FnsYKgxs7h0
- Duration: 11:53
- **Embed Recommendation:** Yes

**3. Enhanced OMEGAMON Implementation and Configuration**
- URL: https://www.youtube.com/watch?v=FuFTOmZO9YE
- Duration: 58:06
- **Embed Recommendation:** Yes

**4. Getting Started with E3270 UI with IBM OMEGAMON**
- URL: https://www.youtube.com/watch?v=B0RZy1LSz3o
- Duration: 6:12
- **Embed Recommendation:** Yes

### Graphics and Screenshots

**1. Sample Enhanced 3270 Screen - Main Interface**
- URL: https://davideellis.wordpress.com/wp-content/uploads/2012/08/1-samplee3270screen.jpg
- Description: Complete sample screen showing Enhanced 3270 UI layout with all major components

**2. Enhanced 3270 UI Screen Parts Diagram**
- URL: https://davideellis.wordpress.com/wp-content/uploads/2012/08/2-screenparts.jpg
- Description: Annotated diagram showing different parts of the Enhanced 3270 UI screen

**3. OMEGAMON Dashboard Edition in Enhanced 3270 UI**
- URL: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEguCngIpUeMMYDP0CPfMpCt63zS5dRysvNARrraDxs6jjEH3o4Bq4yM4Iv8pLMtKtZVF117jH9666yndjI5xUQzJjKpz0ImSXumw4Gs7Dv7wX7C0720cAPKu3uziXTDiOLm2VCB9iqi32Y/s1600/OMEGAMON+Dashboard+Edition+%2528DE%2529.jpg
- Description: Screenshot of OMEGAMON Dashboard Edition features in Enhanced 3270 UI

**4. Minimized Subpanel in Enhanced 3270 UI**
- URL: https://davideellis.wordpress.com/wp-content/uploads/2012/08/11-minimizedsubpanel.jpg
- Description: Screenshot showing minimized subpanel functionality

**10. TOM Situations Editor Interface**
- URL: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjyd1AkazfwIReJqShD48gQAtsjGioLaMCe2aXw_G-2jQ0tNUbDm_qLBKUWIllLvgdgN3TBMufw1VsTzC2cb-3uf2krgzj6BFsJyGXyCA_APTjBoR8FMcccOPf7R5TM3963LVZTH-dEIsM/s1600/TOM+situations.jpg
- Description: Screenshot of Tivoli Operations Manager situations editor

================================================================================

## 6. Deployment Section {#deployment}

### Section Overview
Deployment strategies, architecture planning, and cross-platform considerations.

### Deployment Content

**Key Topics:**
- OMEGAMON architecture overview
- Tivoli Enterprise Monitoring Server (TEMS) deployment
- Tivoli Enterprise Portal (TEP) setup
- Cross-platform deployment (Linux and z/OS)
- POV (Proof of Value) quick deployment
- Hub TEMS configuration

### Related Documentation

**4. OMEGAMON Multi-Tenancy Concepts and Architecture**
- URL: https://www.ibm.com/docs/en/om-shared?topic=tenancy-omegamon-multi-concepts-architecture
- Description: Detailed explanation of OMEGAMON multi-tenancy architecture and implementation concepts

**23. Cross-Platform Quick Deployment Guide for OMEGAMON**
- URL: https://www.ibm.com/docs/en/om-shared?topic=guides-cross-platform-quick-deployment-guide-omegamon
- Description: Quick deployment guide for POV monitoring systems

### Architecture Diagram

**18. Tivoli Enterprise Monitoring Server Architecture**
- URL: https://help.hcl-software.com/workloadautomation/v95/zos/src_man/tep.gif
- Description: Architecture diagram showing TEMS components and relationships
- **Placement:** Prominently display in deployment section

================================================================================

## 7. Maintenance Section {#maintenance}

### Section Overview
**Note:** 106 maintenance-related mentions in source documentation.

Ongoing maintenance procedures, updates, and system health monitoring.

### Maintenance Content

**Key Topics:**
- Regular maintenance procedures
- PTF (Program Temporary Fix) application
- System health monitoring
- Performance optimization
- Workspace management
- Situation and alert maintenance
- Log file management

### Related Documentation

**9. Tivoli Enterprise Portal for DB2 Performance Expert**
- URL: https://www.ibm.com/docs/en/om-db2-pe/5.3.0?topic=components-tivoli-enterprise-portal-tep
- Description: TEP integration with OMEGAMON DB2 Performance Expert

**25. OMEGAMON Best Practices and Performance Guidelines (PDF)**
- URL: https://www.ibm.com/support/pages/sites/default/files/inline-files/$FILE/OMEGAMON%20Best%20Practices%20and%20Performance_Guidelines_V1%202020_0.pdf
- Description: Comprehensive best practices document from January 2020

**26. Best Practices for OMEGAMON Configuration**
- URL: https://www.ibm.com/docs/en/om-shared?topic=configuring-best-practices-configuration
- Description: Best practices for configuring OMEGAMON runtime environments

### Video Resources

**2. Partner Feature: IBM Z Monitoring Configuration Manager**
- URL: https://www.youtube.com/watch?v=FnsYKgxs7h0
- Duration: 11:53

**5. OMEGAMON Enhanced 3270: Events Console and Situations**
- URL: https://www.youtube.com/watch?v=LhfC9Qx2DCc
- Duration: 9:05

**11. OMEGAMON for JVM Monitoring z/OS Connect EE**
- URL: https://www.youtube.com/watch?v=W3Yt6R1Aoxg
- Duration: 9:31

================================================================================

## 8. Diagnostics Section {#diagnostics}

### Section Overview
**Note:** 87 diagnostics-related mentions in source documentation.

Troubleshooting procedures, trace configuration, and problem resolution.

### Troubleshooting Content


### Common Issues and Solutions

**Issue 1: First workspace does not load**
- Symptoms and diagnosis
- Resolution steps
- Prevention measures

**Issue 2: No data condition**
- Symptoms and diagnosis
- Resolution steps
- Prevention measures

### Troubleshooting Documentation

**17. OMEGAMON for Storage on z/OS Troubleshooting Guide (PDF)**
- URL: https://www.ibm.com/docs/SSZKUS_2.2.2/com.ibm.oxes.doc/OMEGAMON_TroubleshootingGuide_V5.5.pdf
- Description: Comprehensive troubleshooting guide focusing on logging and trace features

**18. IBM OMEGAMON for z/OS Troubleshooting Guide (PDF)**
- URL: https://www.ibm.com/docs/en/SS2JNN_5.5.0/pdf/omxezos550_trouble.pdf
- Description: 224-page comprehensive troubleshooting guide

**19. OMEGAMON Monitoring Agent Troubleshooting**
- URL: https://www.ibm.com/docs/en/om-stor/6.1.0?topic=troubleshooting-generic-problems
- Description: Generic troubleshooting procedures for OMEGAMON monitoring agents

**20. OMEGAMON for CICS Troubleshooting Guide**
- URL: https://www.ibm.com/docs/en/omegamon-for-cics/5.6.0?topic=troubleshooting
- Description: Problem determination and resolution for OMEGAMON CICS monitoring

### Video Resources

**19. IBM Z OMEGAMON for CICS and CICS Troubleshooting**
- URL: https://www.youtube.com/watch?v=-n3hnkbs64M
- Duration: 35:05
- Description: Comprehensive video on CICS troubleshooting with OMEGAMON

**20. Partner Feature: Organizing CICS Regions into IBM OMEGAMON Monitoring CICSplexs**
- URL: https://www.youtube.com/watch?v=EyJzM00WZuU
- Duration: Not specified
- Description: Tutorial on organizing CICS regions for monitoring

================================================================================

## 9. Multi-Tenancy Section {#multi-tenancy}

### Section Overview
**CRITICAL:** Multi-tenancy is a major focus with 148 mentions in source documentation.

This section deserves prominent placement and comprehensive coverage.

### Multi-Tenancy Overview

Overview of OMEGAMON multi-tenancy................................................................. 1
OMEGAMON multi-tenancy concepts and architecture............................................................................. 1
OMEGAMON multi-tenancy user types....................................................................................................... 2
OMEGAMON multi-tenancy terminology.....................................................................................................3

### Multi-Tenancy Concepts

**Key Concepts:**
- Tenant isolation and resource separation
- Managed Systems Lists (MSL)
- Tenant definitions in PDS members
- Tenant definitions in RACF
- User types: Regular users, Power users, Super users
- Silent first workspace

### Multi-Tenancy Configuration

Configuration ........................................................................................................ 7
Defining  a Managed Systems List (MSL)......................................................................................................7
Creating an MSL using TEP.....................................................................................................................8
Creating tenant definitions .......................................................................................................................... 9
Creating tenant definitions  in PDS members...................................................................................... 10
Creating tenant definitions  in RACF.....................................................................................................12
Setting the location of the tenant definitions ...................................................................................... 16
Enabling multi-tenancy mode................................................................................................................... 18

### Multi-Tenancy User Types

**Regular Users:**
- Access limited to assigned tenant resources only
- Cannot view other tenants' data
- Standard monitoring capabilities

**Power Users:**
- Extended privileges within their tenant
- Can manage situations and workspaces
- Still restricted to tenant boundaries

**Super Users:**
- Full access across all tenants
- Administrative capabilities
- Typically system programmers or administrators

### Multi-Tenancy Documentation

**3. OMEGAMON Multi-Tenancy Guide (PDF)**
- URL: https://www.ibm.com/docs/en/SSAUBV/pdf/tmsz63fp2_multitenancy.pdf
- Description: Comprehensive guide for configuring and implementing OMEGAMON multi-tenancy mode
- Key Topics:
  - Multi-tenancy concepts and architecture
  - Managed Systems Lists (MSL) configuration
  - Tenant definitions in PDS members and RACF
  - User types (regular, power, super users)
  - Troubleshooting multi-tenancy issues

**4. OMEGAMON Multi-Tenancy Concepts and Architecture**
- URL: https://www.ibm.com/docs/en/om-shared?topic=tenancy-omegamon-multi-concepts-architecture
- Description: Detailed explanation of OMEGAMON multi-tenancy architecture and implementation concepts

**5. OMEGAMON Multi-Tenancy Overview**
- URL: https://www.ibm.com/docs/en/om-shared?topic=tenancy-overview-omegamon-multi
- Description: Overview of OMEGAMON multi-tenancy solution for monitoring separate resource sets

### Graphics and Diagrams

**Note:** Generic multi-tenancy diagrams available but should be used with caution.
Consider creating OMEGAMON-specific multi-tenancy architecture diagram.

**27. Multi-Tenancy Architecture - System Design (Generic)**
- URL: https://media.geeksforgeeks.org/wp-content/uploads/20240826122436/Multi-Tenancy-Architecture---System-Design.webp
- Relevance: Generic multi-tenancy architecture diagram

**28. Secure Multi-Tenancy Architecture with Object Storage (Generic)**
- URL: https://www.pogolinux.com/blog/wp-content/uploads/2022/04/21-Q2-blog-article-framework_quantastor_multi-tenancy.jpg
- Relevance: Generic multi-tenancy security architecture

**30. Multi-Tenancy Storage Architecture (Generic)**
- URL: https://www.pogolinux.com/blog/wp-content/uploads/2022/05/blog-article-diagram-storage_quantastor-multitenancy.jpg
- Relevance: Generic storage multi-tenancy architecture

**1. Generic multi-tenancy diagrams (not OMEGAMON-specific)**
- URL: 
- Relevance: 

**1. OMEGAMON-specific multi-tenancy architecture diagram**
- URL: 
- Relevance: 

================================================================================

## 10. Resources and References {#resources}

### IBM Official Documentation

**1. IBM Documentation Center for OMEGAMON on z/OS**
- URL: https://www.ibm.com/docs/en/omegamon-for-zos
- Description: Official IBM documentation portal providing web-based access to OMEGAMON product publications

**2. IBM Knowledge Center for z/OS**
- URL: https://www.ibm.com/docs/en/zos/2.4.0?topic=guide-overview-knowledge-center-zos
- Description: Web application delivering IBM product publication content from z/OS server systems to web browsers

### IBM Redbooks

**28. Enterprise Java Monitoring on z/OS with OMEGAMON (Redbook)**
- URL: https://www.redbooks.ibm.com/abstracts/redp5429.html
- Description: Practical guide for monitoring Java resources on z/OS

**29. IBM Tivoli OMEGAMON XE V3.1 - Deep Dive on z/OS (Redbook PDF)**
- URL: https://www.redbooks.ibm.com/redbooks/pdfs/sg247155.pdf
- Description: 276-page comprehensive deep dive into OMEGAMON XE

**30. Implementing OMEGAMON XE for Messaging V6.0 (Redbook PDF)**
- URL: https://www.redbooks.ibm.com/redbooks/pdfs/sg247357.pdf
- Description: Implementation guide for OMEGAMON messaging monitoring

### Community Resources

**3. IBMzManage Blog - OMEGAMON Dashboard Edition in Enhanced 3270 UI**
- URL: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEguCngIpUeMMYDP0CPfMpCt63zS5dRysvNARrraDxs6jjEH3o4Bq4yM4Iv8pLMtKtZVF117jH9666yndjI5xUQzJjKpz0ImSXumw4Gs7Dv7wX7C0720cAPKu3uziXTDiOLm2VCB9iqi32Y/s1600/OMEGAMON+Dashboard+Edition+%2528DE%2529.jpg
- Description: Blog post about OMEGAMON Dashboard Edition features

**4. IBMzManage Blog - Situation Edit Support in e3270 UI**
- URL: https://ibmzmanage.blogspot.com/2017/06/situation-edit-support-in-e3270-ui.html
- Description: Technical blog post about situation editing in Enhanced 3270 UI

**14. Tivoli With A z Blog - OMEGAMON DB2 V5.11 Enhanced 3270 UI**
- URL: https://tivoliwithaz.blogspot.com/
- Description: Technical blog covering OMEGAMON DB2 monitoring with Enhanced 3270 UI

### Video Library

**Complete Video Playlist:**
- Total Videos: 30
- IBM OMEGAMON Product Demos Playlist: https://www.youtube.com/playlist?list=PLrS4TQFvievQM7B11qDIVOXlc_-WeEPTZ

================================================================================

## 11. Interactive Elements {#interactive-elements}

### Collapsible Sections
**Implementation:** Use JavaScript to create collapsible/expandable sections for:
- Detailed configuration steps
- Troubleshooting procedures
- Code examples
- Long documentation excerpts

### Tabbed Navigation
**Use Cases:**
- Multi-tenancy user types (Regular/Power/Super users)
- Different installation methods
- Platform-specific instructions (z/OS vs Linux)

### Search Functionality
**Features:**
- Client-side search across all content
- Highlight search results
- Jump to relevant sections

### Smooth Scrolling
**Behavior:**
- Smooth scroll to sections when clicking navigation links
- Offset for fixed navigation bar
- Back-to-top button appears after scrolling

================================================================================

## 12. Multimedia Integration {#multimedia}

### Video Embedding Strategy

**High Priority Videos for Embedding:**

1. **1. 3N IBM Z Configuration Manager – Installing OMEGAMON**
   - URL: https://www.youtube.com/watch?v=6tMZrXbONcM
   - Duration: 44:48
   - Section: Installation

2. **4. Getting Started with E3270 UI with IBM OMEGAMON**
   - URL: https://www.youtube.com/watch?v=B0RZy1LSz3o
   - Duration: 6:12
   - Section: Customization

3. **9. Introduction to IBM Z OMEGAMON Monitor for z/OS (Part 1)**
   - URL: https://www.youtube.com/watch?v=UflJOFwTI1Q
   - Duration: 9:37
   - Section: General

4. **10. Introduction to IBM Z OMEGAMON Monitor for z/OS (Part 2) - Systems Programmer Toolkit**
   - URL: https://www.youtube.com/watch?v=x_Sa_rGC2H4
   - Duration: 9:53
   - Section: General

5. **13. Partner Feature: Introduction to User Interfaces for IBM OMEGAMON**
   - URL: https://www.youtube.com/watch?v=qLoUV7FwpOk
   - Duration: Not specified
   - Section: General

### Image Integration

**Total Images Available: 53**

**Image Categories:**
- Enhanced 3270 UI Screenshots: 6 images
- Dashboard and Monitoring: 4 images
- Configuration Screenshots: 8 images

### Graphics Placement Recommendations

**Hero Section:**
- Use: 7. IBM Z OMEGAMON AI for z/OS - Product Leadspace
- URL: https://www.ibm.com/content/dam/connectedassets-adobe-cms/worldwide-content/creative-assets/s-migr/ul/g/6c/c7/omegamon-for-zos-leadspace.component.xl.ts=1713445262450.png/content/adobe-cms/us/en/products/z-omegamon-ai-zos/_jcr_content/root/leadspace_container/leadspace

**Enhanced 3270 UI Section:**
- 1. Sample Enhanced 3270 Screen - Main Interface
  URL: https://davideellis.wordpress.com/wp-content/uploads/2012/08/1-samplee3270screen.jpg
- 2. Enhanced 3270 UI Screen Parts Diagram
  URL: https://davideellis.wordpress.com/wp-content/uploads/2012/08/2-screenparts.jpg
- 3. OMEGAMON Dashboard Edition in Enhanced 3270 UI
  URL: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEguCngIpUeMMYDP0CPfMpCt63zS5dRysvNARrraDxs6jjEH3o4Bq4yM4Iv8pLMtKtZVF117jH9666yndjI5xUQzJjKpz0ImSXumw4Gs7Dv7wX7C0720cAPKu3uziXTDiOLm2VCB9iqi32Y/s1600/OMEGAMON+Dashboard+Edition+%2528DE%2529.jpg

**Architecture Section:**
- 18. Tivoli Enterprise Monitoring Server Architecture
  URL: https://help.hcl-software.com/workloadautomation/v95/zos/src_man/tep.gif

================================================================================

## Document Metadata

**Total Documentation Links:** 30
**Total Video Resources:** 30
**Total Images:** 53
**Total Web Sources:** 30
**PDF Content Pages:** Extracted from multi-tenancy guide

**Content Statistics from PDF:**
- Installation mentions: 34
- Customization mentions: 225 (HIGHEST)
- Deployment mentions: 42
- Maintenance mentions: 106
- Diagnostics mentions: 87
- Multi-tenancy mentions: 148 (CRITICAL FOCUS)
- OMEGAMON mentions: 200

================================================================================

## END OF CONTENT SPECIFICATION
================================================================================