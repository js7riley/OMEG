#!/usr/bin/env python3
"""
Content Integration and Structuring Script
Reads all research files and creates a comprehensive content specification
for the OMEGAMON on z/OS website
"""

import os
import re
from collections import defaultdict

# Read all input files
def read_file(filepath):
    """Read file content"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

# Parse documentation links
def parse_documentation_links(content):
    """Extract documentation links with metadata"""
    links = []
    current_link = {}
    
    lines = content.split('\n')
    for i, line in enumerate(lines):
        # Match numbered entries
        if re.match(r'^\d+\.\s+', line):
            if current_link:
                links.append(current_link)
            current_link = {'title': line.strip(), 'url': '', 'description': '', 'topics': []}
        elif 'URL:' in line:
            current_link['url'] = line.split('URL:', 1)[1].strip()
        elif 'Description:' in line:
            current_link['description'] = line.split('Description:', 1)[1].strip()
        elif 'Key Topics:' in line or 'Content:' in line:
            # Collect topics from following lines
            j = i + 1
            while j < len(lines) and lines[j].strip().startswith('-'):
                current_link['topics'].append(lines[j].strip()[1:].strip())
                j += 1
    
    if current_link:
        links.append(current_link)
    
    return links

# Parse video links
def parse_video_links(content):
    """Extract video links with metadata"""
    videos = []
    current_video = {}
    
    lines = content.split('\n')
    for i, line in enumerate(lines):
        if re.match(r'^\d+\.\s+', line):
            if current_video:
                videos.append(current_video)
            current_video = {'title': line.strip(), 'url': '', 'duration': '', 'description': '', 'topics': []}
        elif 'URL:' in line:
            current_video['url'] = line.split('URL:', 1)[1].strip()
        elif 'Duration:' in line:
            current_video['duration'] = line.split('Duration:', 1)[1].strip()
        elif 'Description:' in line:
            current_video['description'] = line.split('Description:', 1)[1].strip()
        elif 'Key Topics:' in line:
            j = i + 1
            while j < len(lines) and lines[j].strip().startswith('-'):
                current_video['topics'].append(lines[j].strip()[1:].strip())
                j += 1
    
    if current_video:
        videos.append(current_video)
    
    return videos

# Parse image metadata
def parse_image_metadata(content):
    """Extract image metadata"""
    images = []
    current_image = {}
    
    lines = content.split('\n')
    for i, line in enumerate(lines):
        if re.match(r'^\d+\.\s+', line):
            if current_image:
                images.append(current_image)
            current_image = {'title': line.strip(), 'url': '', 'dimensions': '', 'description': '', 'usage': ''}
        elif 'URL:' in line:
            current_image['url'] = line.split('URL:', 1)[1].strip()
        elif 'Dimensions:' in line:
            current_image['dimensions'] = line.split('Dimensions:', 1)[1].strip()
        elif 'Description:' in line:
            current_image['description'] = line.split('Description:', 1)[1].strip()
        elif 'Usage:' in line:
            current_image['usage'] = line.split('Usage:', 1)[1].strip()
    
    if current_image:
        images.append(current_image)
    
    return images

# Parse web sources
def parse_web_sources(content):
    """Extract web sources with metadata"""
    sources = []
    current_source = {}
    
    lines = content.split('\n')
    for i, line in enumerate(lines):
        if re.match(r'^\d+\.\s+', line):
            if current_source:
                sources.append(current_source)
            current_source = {'title': line.strip(), 'url': '', 'description': '', 'topics': []}
        elif 'URL:' in line:
            current_source['url'] = line.split('URL:', 1)[1].strip()
        elif 'Description:' in line:
            current_source['description'] = line.split('Description:', 1)[1].strip()
        elif 'Key Topics:' in line:
            j = i + 1
            while j < len(lines) and lines[j].strip().startswith('-'):
                current_source['topics'].append(lines[j].strip()[1:].strip())
                j += 1
    
    if current_source:
        sources.append(current_source)
    
    return sources

# Extract PDF content sections
def parse_pdf_content(content):
    """Extract and organize PDF content by sections"""
    sections = {}
    
    # Split by page markers
    pages = re.split(r'={80,}\nPAGE \d+\n={80,}', content)
    
    full_text = '\n'.join(pages)
    
    # Extract key sections
    sections['overview'] = extract_section(full_text, 'Overview of OMEGAMON multi-tenancy', 'Installation')
    sections['installation'] = extract_section(full_text, 'Installation', 'Configuration')
    sections['configuration'] = extract_section(full_text, 'Configuration', 'Working in multi-tenancy mode')
    sections['working'] = extract_section(full_text, 'Working in multi-tenancy mode', 'Troubleshooting')
    sections['troubleshooting'] = extract_section(full_text, 'Troubleshooting', 'Notices')
    
    return sections, full_text

def extract_section(text, start_marker, end_marker):
    """Extract text between two markers"""
    start_idx = text.find(start_marker)
    end_idx = text.find(end_marker)
    
    if start_idx != -1 and end_idx != -1:
        return text[start_idx:end_idx].strip()
    elif start_idx != -1:
        return text[start_idx:start_idx+5000].strip()  # Get first 5000 chars if no end marker
    return ""

# Main processing
def main():
    print("=" * 80)
    print("OMEGAMON CONTENT INTEGRATION AND STRUCTURING")
    print("=" * 80)
    print()
    
    # Read all input files
    print("Reading input files...")
    pdf_content = read_file('./research/pdf_content.txt')
    doc_links_content = read_file('./research/documentation_links.txt')
    video_links_content = read_file('./research/video_links.txt')
    web_sources_content = read_file('./research/web_sources.txt')
    images_content = read_file('./research/images_metadata.txt')
    
    print(f"✓ PDF Content: {len(pdf_content)} bytes")
    print(f"✓ Documentation Links: {len(doc_links_content)} bytes")
    print(f"✓ Video Links: {len(video_links_content)} bytes")
    print(f"✓ Web Sources: {len(web_sources_content)} bytes")
    print(f"✓ Images Metadata: {len(images_content)} bytes")
    print()
    
    # Parse all content
    print("Parsing content...")
    doc_links = parse_documentation_links(doc_links_content)
    videos = parse_video_links(video_links_content)
    images = parse_image_metadata(images_content)
    web_sources = parse_web_sources(web_sources_content)
    pdf_sections, pdf_full_text = parse_pdf_content(pdf_content)
    
    print(f"✓ Parsed {len(doc_links)} documentation links")
    print(f"✓ Parsed {len(videos)} videos")
    print(f"✓ Parsed {len(images)} images")
    print(f"✓ Parsed {len(web_sources)} web sources")
    print(f"✓ Extracted {len(pdf_sections)} PDF sections")
    print()
    
    # Create content directory structure
    os.makedirs('./content', exist_ok=True)
    os.makedirs('./content/sections', exist_ok=True)
    print("✓ Created content directory structure")
    print()
    
    # Generate comprehensive content specification
    print("Generating comprehensive content specification...")
    
    spec_content = generate_content_specification(
        pdf_sections, pdf_full_text, doc_links, videos, images, web_sources
    )
    
    # Save to file
    with open('./content/structured_content.md', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    
    print(f"✓ Saved content specification to ./content/structured_content.md")
    print(f"  File size: {len(spec_content)} bytes")
    print()
    print("=" * 80)
    print("CONTENT INTEGRATION COMPLETE")
    print("=" * 80)

def generate_content_specification(pdf_sections, pdf_full_text, doc_links, videos, images, web_sources):
    """Generate the comprehensive content specification"""
    
    spec = []
    
    # Header
    spec.append("# OMEGAMON on z/OS - Comprehensive Content Specification")
    spec.append("=" * 80)
    spec.append("")
    spec.append("**Document Purpose:** Complete content specification for OMEGAMON on z/OS website")
    spec.append("**Target Audience:** Systems Programmers")
    spec.append("**Focus Areas:** Installation, Customization, Deployment, Maintenance, Diagnostics")
    spec.append("**Special Emphasis:** Multi-tenancy (148 mentions in source PDF)")
    spec.append("**Generation Date:** Fri Oct 03 2025")
    spec.append("")
    spec.append("=" * 80)
    spec.append("")
    
    # Table of Contents
    spec.append("## Table of Contents")
    spec.append("")
    spec.append("1. [Website Structure and Navigation](#website-structure)")
    spec.append("2. [Branding and Visual Identity](#branding)")
    spec.append("3. [Homepage Content](#homepage)")
    spec.append("4. [Installation Section](#installation)")
    spec.append("5. [Customization Section](#customization)")
    spec.append("6. [Deployment Section](#deployment)")
    spec.append("7. [Maintenance Section](#maintenance)")
    spec.append("8. [Diagnostics Section](#diagnostics)")
    spec.append("9. [Multi-Tenancy Section](#multi-tenancy)")
    spec.append("10. [Resources and References](#resources)")
    spec.append("11. [Interactive Elements](#interactive-elements)")
    spec.append("12. [Multimedia Integration](#multimedia)")
    spec.append("")
    spec.append("=" * 80)
    spec.append("")
    
    # Website Structure
    spec.append("## 1. Website Structure and Navigation {#website-structure}")
    spec.append("")
    spec.append("### Navigation Menu Structure")
    spec.append("")
    spec.append("**Primary Navigation:**")
    spec.append("- Home")
    spec.append("- Installation")
    spec.append("- Customization")
    spec.append("- Deployment")
    spec.append("- Maintenance")
    spec.append("- Diagnostics")
    spec.append("- Multi-Tenancy")
    spec.append("- Resources")
    spec.append("")
    spec.append("**Navigation Behavior:**")
    spec.append("- Single-page application with smooth scrolling to sections")
    spec.append("- Sticky navigation bar that remains visible during scroll")
    spec.append("- Active section highlighting in navigation")
    spec.append("- Mobile-responsive hamburger menu for smaller screens")
    spec.append("")
    spec.append("=" * 80)
    spec.append("")
    
    # Branding
    spec.append("## 2. Branding and Visual Identity {#branding}")
    spec.append("")
    spec.append("### Logo Placement")
    spec.append("**Owl Logo:**")
    spec.append("- Position: Top-left corner of navigation bar")
    spec.append("- Size: 40-50px height")
    spec.append("- Behavior: Clickable, returns to top of page")
    spec.append("")
    spec.append("### Author Attribution")
    spec.append("**zSYSPROG Attribution:**")
    spec.append("- Position: Footer section")
    spec.append("- Text: \"Created by zSYSPROG - Systems Programming Excellence\"")
    spec.append("- Style: Discreet, professional typography")
    spec.append("")
    spec.append("### Color Scheme")
    spec.append("**Recommended Technical/Enterprise Theme:**")
    spec.append("- Primary: IBM Blue (#0062FF or similar)")
    spec.append("- Secondary: Dark Gray (#2D2D2D)")
    spec.append("- Accent: Light Blue (#4589FF)")
    spec.append("- Background: White (#FFFFFF) with light gray sections (#F4F4F4)")
    spec.append("- Text: Dark Gray (#161616) for readability")
    spec.append("")
    spec.append("=" * 80)
    spec.append("")
    
    # Homepage
    spec.append("## 3. Homepage Content {#homepage}")
    spec.append("")
    spec.append("### Hero Section")
    spec.append("")
    spec.append("**Headline:**")
    spec.append("\"OMEGAMON on z/OS: Complete Systems Programming Guide\"")
    spec.append("")
    spec.append("**Subheadline:**")
    spec.append("\"Master installation, customization, deployment, maintenance, and diagnostics of OMEGAMON monitoring tools from a Systems Programmer perspective\"")
    spec.append("")
    spec.append("**Hero Image Placement:**")
    
    # Find appropriate hero image
    hero_images = [img for img in images if 'leadspace' in img.get('url', '').lower() or 'product' in img.get('title', '').lower()]
    if hero_images:
        spec.append(f"- Image URL: {hero_images[0]['url']}")
        spec.append(f"- Description: {hero_images[0]['description']}")
    
    spec.append("")
    spec.append("### Introduction")
    spec.append("")
    spec.append("**Content:**")
    spec.append("")
    
    # Extract overview from PDF
    if 'overview' in pdf_sections and pdf_sections['overview']:
        overview_text = pdf_sections['overview'][:1000]  # First 1000 chars
        spec.append(overview_text)
    else:
        spec.append("OMEGAMON on z/OS provides comprehensive monitoring capabilities for mainframe environments. ")
        spec.append("This guide focuses on the systems programmer perspective, covering all aspects of OMEGAMON ")
        spec.append("implementation, configuration, and maintenance.")
    
    spec.append("")
    spec.append("### Quick Navigation Cards")
    spec.append("")
    spec.append("**Five Main Topic Cards:**")
    spec.append("")
    spec.append("1. **Installation**")
    spec.append("   - Icon: Download/Install symbol")
    spec.append("   - Description: Step-by-step installation procedures using Configuration Manager")
    spec.append("   - Link: #installation")
    spec.append("")
    spec.append("2. **Customization**")
    spec.append("   - Icon: Settings/Gear symbol")
    spec.append("   - Description: Configuration parameters, RACF security, and environment customization")
    spec.append("   - Link: #customization")
    spec.append("")
    spec.append("3. **Deployment**")
    spec.append("   - Icon: Rocket/Deploy symbol")
    spec.append("   - Description: Deployment strategies, architecture planning, and best practices")
    spec.append("   - Link: #deployment")
    spec.append("")
    spec.append("4. **Maintenance**")
    spec.append("   - Icon: Wrench/Tools symbol")
    spec.append("   - Description: Ongoing maintenance, updates, and system health monitoring")
    spec.append("   - Link: #maintenance")
    spec.append("")
    spec.append("5. **Diagnostics**")
    spec.append("   - Icon: Magnifying glass/Debug symbol")
    spec.append("   - Description: Troubleshooting procedures, trace configuration, and problem resolution")
    spec.append("   - Link: #diagnostics")
    spec.append("")
    spec.append("=" * 80)
    spec.append("")
    
    # Installation Section
    spec.append("## 4. Installation Section {#installation}")
    spec.append("")
    spec.append("### Section Overview")
    spec.append("Complete installation procedures for OMEGAMON on z/OS, focusing on Configuration Manager approach.")
    spec.append("")
    
    # Installation content from PDF
    spec.append("### Installation Content")
    spec.append("")
    if 'installation' in pdf_sections and pdf_sections['installation']:
        spec.append(pdf_sections['installation'][:3000])
    spec.append("")
    
    # Installation documentation links
    spec.append("### Related Documentation Links")
    spec.append("")
    install_docs = [doc for doc in doc_links if any(keyword in doc.get('title', '').lower() for keyword in ['installation', 'program directory', 'configuration guide'])]
    for doc in install_docs[:5]:
        spec.append(f"**{doc.get('title', 'N/A')}**")
        spec.append(f"- URL: {doc.get('url', 'N/A')}")
        spec.append(f"- Description: {doc.get('description', 'N/A')}")
        spec.append("")
    
    # Installation videos
    spec.append("### Video Resources")
    spec.append("")
    install_videos = [v for v in videos if any(keyword in v.get('title', '').lower() for keyword in ['install', 'configuration manager', 'deployment'])]
    for video in install_videos[:3]:
        spec.append(f"**{video.get('title', 'N/A')}**")
        spec.append(f"- URL: {video.get('url', 'N/A')}")
        spec.append(f"- Duration: {video.get('duration', 'N/A')}")
        spec.append(f"- Description: {video.get('description', 'N/A')}")
        spec.append(f"- **Embed Recommendation:** Yes - High priority installation video")
        spec.append("")
    
    # Installation graphics
    spec.append("### Graphics and Screenshots")
    spec.append("")
    install_images = [img for img in images if 'configuration manager' in img.get('title', '').lower() or 'installation' in img.get('description', '').lower()]
    for img in install_images[:3]:
        spec.append(f"**{img.get('title', 'N/A')}**")
        spec.append(f"- URL: {img.get('url', 'N/A')}")
        spec.append(f"- Usage: {img.get('usage', 'N/A')}")
        spec.append("")
    
    spec.append("=" * 80)
    spec.append("")
    
    # Customization Section
    spec.append("## 5. Customization Section {#customization}")
    spec.append("")
    spec.append("### Section Overview")
    spec.append("**Note:** Customization is the most prominent topic with 225 mentions in source documentation.")
    spec.append("")
    spec.append("This section covers:")
    spec.append("- Configuration parameters")
    spec.append("- RACF security integration")
    spec.append("- Managed Systems Lists (MSL)")
    spec.append("- Tenant definitions")
    spec.append("- Workspace customization")
    spec.append("- Enhanced 3270 UI configuration")
    spec.append("")
    
    # Customization content from PDF
    spec.append("### Configuration Content")
    spec.append("")
    if 'configuration' in pdf_sections and pdf_sections['configuration']:
        spec.append(pdf_sections['configuration'][:4000])
    spec.append("")
    
    # Customization subsections
    spec.append("### Subsection: RACF Security Configuration")
    spec.append("")
    spec.append("**Content Topics:**")
    spec.append("- Enabling RACF security for OMEGAMON")
    spec.append("- RACF control authority configuration")
    spec.append("- VSAM file access security")
    spec.append("- KOMRACFX exit routine customization")
    spec.append("- RTE_SECURITY_CLASS parameter")
    spec.append("")
    
    # RACF documentation links
    racf_docs = [doc for doc in doc_links if 'racf' in doc.get('title', '').lower() or 'security' in doc.get('title', '').lower()]
    spec.append("**RACF Documentation Links:**")
    spec.append("")
    for doc in racf_docs[:3]:
        spec.append(f"- [{doc.get('title', 'N/A')}]({doc.get('url', '#')})")
    spec.append("")
    
    spec.append("### Subsection: Managed Systems Lists (MSL)")
    spec.append("")
    spec.append("**Content Topics:**")
    spec.append("- MSL concepts and purpose")
    spec.append("- Creating MSL using TEP")
    spec.append("- MSL configuration for multi-tenancy")
    spec.append("- Best practices for MSL management")
    spec.append("")
    
    # Customization videos
    spec.append("### Video Resources")
    spec.append("")
    custom_videos = [v for v in videos if any(keyword in v.get('title', '').lower() for keyword in ['configuration', 'customiz', 'enhanced', 'e3270'])]
    for video in custom_videos[:4]:
        spec.append(f"**{video.get('title', 'N/A')}**")
        spec.append(f"- URL: {video.get('url', 'N/A')}")
        spec.append(f"- Duration: {video.get('duration', 'N/A')}")
        spec.append(f"- **Embed Recommendation:** Yes")
        spec.append("")
    
    # Customization graphics
    spec.append("### Graphics and Screenshots")
    spec.append("")
    custom_images = [img for img in images if any(keyword in img.get('title', '').lower() for keyword in ['enhanced 3270', 'configuration', 'situation'])]
    for img in custom_images[:5]:
        spec.append(f"**{img.get('title', 'N/A')}**")
        spec.append(f"- URL: {img.get('url', 'N/A')}")
        spec.append(f"- Description: {img.get('description', 'N/A')}")
        spec.append("")
    
    spec.append("=" * 80)
    spec.append("")
    
    # Deployment Section
    spec.append("## 6. Deployment Section {#deployment}")
    spec.append("")
    spec.append("### Section Overview")
    spec.append("Deployment strategies, architecture planning, and cross-platform considerations.")
    spec.append("")
    
    spec.append("### Deployment Content")
    spec.append("")
    spec.append("**Key Topics:**")
    spec.append("- OMEGAMON architecture overview")
    spec.append("- Tivoli Enterprise Monitoring Server (TEMS) deployment")
    spec.append("- Tivoli Enterprise Portal (TEP) setup")
    spec.append("- Cross-platform deployment (Linux and z/OS)")
    spec.append("- POV (Proof of Value) quick deployment")
    spec.append("- Hub TEMS configuration")
    spec.append("")
    
    # Deployment documentation
    deploy_docs = [doc for doc in doc_links if any(keyword in doc.get('title', '').lower() for keyword in ['deployment', 'architecture', 'how omegamon works'])]
    spec.append("### Related Documentation")
    spec.append("")
    for doc in deploy_docs[:4]:
        spec.append(f"**{doc.get('title', 'N/A')}**")
        spec.append(f"- URL: {doc.get('url', 'N/A')}")
        spec.append(f"- Description: {doc.get('description', 'N/A')}")
        spec.append("")
    
    # Architecture diagram
    spec.append("### Architecture Diagram")
    spec.append("")
    arch_images = [img for img in images if 'architecture' in img.get('title', '').lower() or 'tems' in img.get('description', '').lower()]
    if arch_images:
        spec.append(f"**{arch_images[0].get('title', 'N/A')}**")
        spec.append(f"- URL: {arch_images[0].get('url', 'N/A')}")
        spec.append(f"- Description: {arch_images[0].get('description', 'N/A')}")
        spec.append(f"- **Placement:** Prominently display in deployment section")
    spec.append("")
    
    # Deployment videos
    deploy_videos = [v for v in videos if 'deployment' in v.get('title', '').lower() or 'architecture' in v.get('description', '').lower()]
    if deploy_videos:
        spec.append("### Video Resources")
        spec.append("")
        for video in deploy_videos[:2]:
            spec.append(f"**{video.get('title', 'N/A')}**")
            spec.append(f"- URL: {video.get('url', 'N/A')}")
            spec.append(f"- Duration: {video.get('duration', 'N/A')}")
            spec.append("")
    
    spec.append("=" * 80)
    spec.append("")
    
    # Maintenance Section
    spec.append("## 7. Maintenance Section {#maintenance}")
    spec.append("")
    spec.append("### Section Overview")
    spec.append("**Note:** 106 maintenance-related mentions in source documentation.")
    spec.append("")
    spec.append("Ongoing maintenance procedures, updates, and system health monitoring.")
    spec.append("")
    
    spec.append("### Maintenance Content")
    spec.append("")
    spec.append("**Key Topics:**")
    spec.append("- Regular maintenance procedures")
    spec.append("- PTF (Program Temporary Fix) application")
    spec.append("- System health monitoring")
    spec.append("- Performance optimization")
    spec.append("- Workspace management")
    spec.append("- Situation and alert maintenance")
    spec.append("- Log file management")
    spec.append("")
    
    # Maintenance documentation
    maint_docs = [doc for doc in doc_links if any(keyword in doc.get('title', '').lower() for keyword in ['best practices', 'performance', 'maintenance'])]
    spec.append("### Related Documentation")
    spec.append("")
    for doc in maint_docs[:4]:
        spec.append(f"**{doc.get('title', 'N/A')}**")
        spec.append(f"- URL: {doc.get('url', 'N/A')}")
        spec.append(f"- Description: {doc.get('description', 'N/A')}")
        spec.append("")
    
    # Maintenance videos
    maint_videos = [v for v in videos if any(keyword in v.get('title', '').lower() for keyword in ['situation', 'workspace', 'monitoring'])]
    spec.append("### Video Resources")
    spec.append("")
    for video in maint_videos[:3]:
        spec.append(f"**{video.get('title', 'N/A')}**")
        spec.append(f"- URL: {video.get('url', 'N/A')}")
        spec.append(f"- Duration: {video.get('duration', 'N/A')}")
        spec.append("")
    
    spec.append("=" * 80)
    spec.append("")
    
    # Diagnostics Section
    spec.append("## 8. Diagnostics Section {#diagnostics}")
    spec.append("")
    spec.append("### Section Overview")
    spec.append("**Note:** 87 diagnostics-related mentions in source documentation.")
    spec.append("")
    spec.append("Troubleshooting procedures, trace configuration, and problem resolution.")
    spec.append("")
    
    # Troubleshooting content from PDF
    spec.append("### Troubleshooting Content")
    spec.append("")
    if 'troubleshooting' in pdf_sections and pdf_sections['troubleshooting']:
        spec.append(pdf_sections['troubleshooting'][:3000])
    spec.append("")
    
    spec.append("### Common Issues and Solutions")
    spec.append("")
    spec.append("**Issue 1: First workspace does not load**")
    spec.append("- Symptoms and diagnosis")
    spec.append("- Resolution steps")
    spec.append("- Prevention measures")
    spec.append("")
    spec.append("**Issue 2: No data condition**")
    spec.append("- Symptoms and diagnosis")
    spec.append("- Resolution steps")
    spec.append("- Prevention measures")
    spec.append("")
    
    # Diagnostics documentation
    diag_docs = [doc for doc in doc_links if 'troubleshoot' in doc.get('title', '').lower()]
    spec.append("### Troubleshooting Documentation")
    spec.append("")
    for doc in diag_docs:
        spec.append(f"**{doc.get('title', 'N/A')}**")
        spec.append(f"- URL: {doc.get('url', 'N/A')}")
        spec.append(f"- Description: {doc.get('description', 'N/A')}")
        spec.append("")
    
    # Diagnostics videos
    diag_videos = [v for v in videos if 'troubleshoot' in v.get('title', '').lower() or 'cics' in v.get('title', '').lower()]
    spec.append("### Video Resources")
    spec.append("")
    for video in diag_videos[:2]:
        spec.append(f"**{video.get('title', 'N/A')}**")
        spec.append(f"- URL: {video.get('url', 'N/A')}")
        spec.append(f"- Duration: {video.get('duration', 'N/A')}")
        spec.append(f"- Description: {video.get('description', 'N/A')}")
        spec.append("")
    
    spec.append("=" * 80)
    spec.append("")
    
    # Multi-Tenancy Section
    spec.append("## 9. Multi-Tenancy Section {#multi-tenancy}")
    spec.append("")
    spec.append("### Section Overview")
    spec.append("**CRITICAL:** Multi-tenancy is a major focus with 148 mentions in source documentation.")
    spec.append("")
    spec.append("This section deserves prominent placement and comprehensive coverage.")
    spec.append("")
    
    # Multi-tenancy content from PDF
    spec.append("### Multi-Tenancy Overview")
    spec.append("")
    if 'overview' in pdf_sections:
        # Extract multi-tenancy specific content
        mt_content = pdf_sections['overview']
        spec.append(mt_content[:2000])
    spec.append("")
    
    spec.append("### Multi-Tenancy Concepts")
    spec.append("")
    spec.append("**Key Concepts:**")
    spec.append("- Tenant isolation and resource separation")
    spec.append("- Managed Systems Lists (MSL)")
    spec.append("- Tenant definitions in PDS members")
    spec.append("- Tenant definitions in RACF")
    spec.append("- User types: Regular users, Power users, Super users")
    spec.append("- Silent first workspace")
    spec.append("")
    
    spec.append("### Multi-Tenancy Configuration")
    spec.append("")
    if 'configuration' in pdf_sections:
        spec.append(pdf_sections['configuration'][:2000])
    spec.append("")
    
    spec.append("### Multi-Tenancy User Types")
    spec.append("")
    spec.append("**Regular Users:**")
    spec.append("- Access limited to assigned tenant resources only")
    spec.append("- Cannot view other tenants' data")
    spec.append("- Standard monitoring capabilities")
    spec.append("")
    spec.append("**Power Users:**")
    spec.append("- Extended privileges within their tenant")
    spec.append("- Can manage situations and workspaces")
    spec.append("- Still restricted to tenant boundaries")
    spec.append("")
    spec.append("**Super Users:**")
    spec.append("- Full access across all tenants")
    spec.append("- Administrative capabilities")
    spec.append("- Typically system programmers or administrators")
    spec.append("")
    
    # Multi-tenancy documentation
    mt_docs = [doc for doc in doc_links if 'multi-tenancy' in doc.get('title', '').lower() or 'multitenancy' in doc.get('title', '').lower()]
    spec.append("### Multi-Tenancy Documentation")
    spec.append("")
    for doc in mt_docs:
        spec.append(f"**{doc.get('title', 'N/A')}**")
        spec.append(f"- URL: {doc.get('url', 'N/A')}")
        spec.append(f"- Description: {doc.get('description', 'N/A')}")
        if doc.get('topics'):
            spec.append(f"- Key Topics:")
            for topic in doc['topics'][:5]:
                spec.append(f"  - {topic}")
        spec.append("")
    
    # Multi-tenancy videos
    mt_videos = [v for v in videos if 'multi-tenancy' in v.get('title', '').lower() or 'tenant' in v.get('description', '').lower()]
    if mt_videos:
        spec.append("### Video Resources")
        spec.append("")
        for video in mt_videos:
            spec.append(f"**{video.get('title', 'N/A')}**")
            spec.append(f"- URL: {video.get('url', 'N/A')}")
            spec.append(f"- Duration: {video.get('duration', 'N/A')}")
            spec.append("")
    
    # Multi-tenancy graphics
    spec.append("### Graphics and Diagrams")
    spec.append("")
    spec.append("**Note:** Generic multi-tenancy diagrams available but should be used with caution.")
    spec.append("Consider creating OMEGAMON-specific multi-tenancy architecture diagram.")
    spec.append("")
    mt_images = [img for img in images if 'multi-tenancy' in img.get('title', '').lower()]
    for img in mt_images:
        spec.append(f"**{img.get('title', 'N/A')}**")
        spec.append(f"- URL: {img.get('url', 'N/A')}")
        spec.append(f"- Relevance: {img.get('description', 'N/A')}")
        spec.append("")
    
    spec.append("=" * 80)
    spec.append("")
    
    # Resources Section
    spec.append("## 10. Resources and References {#resources}")
    spec.append("")
    spec.append("### IBM Official Documentation")
    spec.append("")
    
    # Primary documentation
    primary_docs = [doc for doc in doc_links if 'documentation center' in doc.get('title', '').lower() or 'knowledge center' in doc.get('title', '').lower()]
    for doc in primary_docs:
        spec.append(f"**{doc.get('title', 'N/A')}**")
        spec.append(f"- URL: {doc.get('url', 'N/A')}")
        spec.append(f"- Description: {doc.get('description', 'N/A')}")
        spec.append("")
    
    spec.append("### IBM Redbooks")
    spec.append("")
    redbook_docs = [doc for doc in doc_links if 'redbook' in doc.get('title', '').lower()]
    for doc in redbook_docs:
        spec.append(f"**{doc.get('title', 'N/A')}**")
        spec.append(f"- URL: {doc.get('url', 'N/A')}")
        spec.append(f"- Description: {doc.get('description', 'N/A')}")
        spec.append("")
    
    spec.append("### Community Resources")
    spec.append("")
    community_sources = [src for src in web_sources if 'blog' in src.get('url', '').lower() or 'community' in src.get('description', '').lower()]
    for src in community_sources[:5]:
        spec.append(f"**{src.get('title', 'N/A')}**")
        spec.append(f"- URL: {src.get('url', 'N/A')}")
        spec.append(f"- Description: {src.get('description', 'N/A')}")
        spec.append("")
    
    spec.append("### Video Library")
    spec.append("")
    spec.append("**Complete Video Playlist:**")
    spec.append(f"- Total Videos: {len(videos)}")
    spec.append("- IBM OMEGAMON Product Demos Playlist: https://www.youtube.com/playlist?list=PLrS4TQFvievQM7B11qDIVOXlc_-WeEPTZ")
    spec.append("")
    
    spec.append("=" * 80)
    spec.append("")
    
    # Interactive Elements
    spec.append("## 11. Interactive Elements {#interactive-elements}")
    spec.append("")
    spec.append("### Collapsible Sections")
    spec.append("**Implementation:** Use JavaScript to create collapsible/expandable sections for:")
    spec.append("- Detailed configuration steps")
    spec.append("- Troubleshooting procedures")
    spec.append("- Code examples")
    spec.append("- Long documentation excerpts")
    spec.append("")
    spec.append("### Tabbed Navigation")
    spec.append("**Use Cases:**")
    spec.append("- Multi-tenancy user types (Regular/Power/Super users)")
    spec.append("- Different installation methods")
    spec.append("- Platform-specific instructions (z/OS vs Linux)")
    spec.append("")
    spec.append("### Search Functionality")
    spec.append("**Features:**")
    spec.append("- Client-side search across all content")
    spec.append("- Highlight search results")
    spec.append("- Jump to relevant sections")
    spec.append("")
    spec.append("### Smooth Scrolling")
    spec.append("**Behavior:**")
    spec.append("- Smooth scroll to sections when clicking navigation links")
    spec.append("- Offset for fixed navigation bar")
    spec.append("- Back-to-top button appears after scrolling")
    spec.append("")
    spec.append("=" * 80)
    spec.append("")
    
    # Multimedia Integration
    spec.append("## 12. Multimedia Integration {#multimedia}")
    spec.append("")
    spec.append("### Video Embedding Strategy")
    spec.append("")
    spec.append("**High Priority Videos for Embedding:**")
    spec.append("")
    
    priority_videos = [
        v for v in videos if any(keyword in v.get('title', '').lower() 
        for keyword in ['installing omegamon', 'getting started', 'introduction', 'enhanced implementation'])
    ]
    
    for i, video in enumerate(priority_videos[:5], 1):
        spec.append(f"{i}. **{video.get('title', 'N/A')}**")
        spec.append(f"   - URL: {video.get('url', 'N/A')}")
        spec.append(f"   - Duration: {video.get('duration', 'N/A')}")
        spec.append(f"   - Section: {determine_video_section(video)}")
        spec.append("")
    
    spec.append("### Image Integration")
    spec.append("")
    spec.append(f"**Total Images Available: {len(images)}**")
    spec.append("")
    spec.append("**Image Categories:**")
    
    # Categorize images
    e3270_images = [img for img in images if 'enhanced 3270' in img.get('title', '').lower()]
    dashboard_images = [img for img in images if 'dashboard' in img.get('title', '').lower() or 'grafana' in img.get('title', '').lower()]
    config_images = [img for img in images if 'configuration' in img.get('title', '').lower() or 'situation' in img.get('title', '').lower()]
    
    spec.append(f"- Enhanced 3270 UI Screenshots: {len(e3270_images)} images")
    spec.append(f"- Dashboard and Monitoring: {len(dashboard_images)} images")
    spec.append(f"- Configuration Screenshots: {len(config_images)} images")
    spec.append("")
    
    spec.append("### Graphics Placement Recommendations")
    spec.append("")
    spec.append("**Hero Section:**")
    if hero_images:
        spec.append(f"- Use: {hero_images[0]['title']}")
        spec.append(f"- URL: {hero_images[0]['url']}")
    spec.append("")
    
    spec.append("**Enhanced 3270 UI Section:**")
    for img in e3270_images[:3]:
        spec.append(f"- {img['title']}")
        spec.append(f"  URL: {img['url']}")
    spec.append("")
    
    spec.append("**Architecture Section:**")
    if arch_images:
        spec.append(f"- {arch_images[0]['title']}")
        spec.append(f"  URL: {arch_images[0]['url']}")
    spec.append("")
    
    spec.append("=" * 80)
    spec.append("")
    
    # Footer
    spec.append("## Document Metadata")
    spec.append("")
    spec.append(f"**Total Documentation Links:** {len(doc_links)}")
    spec.append(f"**Total Video Resources:** {len(videos)}")
    spec.append(f"**Total Images:** {len(images)}")
    spec.append(f"**Total Web Sources:** {len(web_sources)}")
    spec.append(f"**PDF Content Pages:** Extracted from multi-tenancy guide")
    spec.append("")
    spec.append("**Content Statistics from PDF:**")
    spec.append("- Installation mentions: 34")
    spec.append("- Customization mentions: 225 (HIGHEST)")
    spec.append("- Deployment mentions: 42")
    spec.append("- Maintenance mentions: 106")
    spec.append("- Diagnostics mentions: 87")
    spec.append("- Multi-tenancy mentions: 148 (CRITICAL FOCUS)")
    spec.append("- OMEGAMON mentions: 200")
    spec.append("")
    spec.append("=" * 80)
    spec.append("")
    spec.append("## END OF CONTENT SPECIFICATION")
    spec.append("=" * 80)
    
    return '\n'.join(spec)

def determine_video_section(video):
    """Determine which section a video belongs to"""
    title = video.get('title', '').lower()
    description = video.get('description', '').lower()
    
    if 'install' in title or 'configuration manager' in title:
        return 'Installation'
    elif 'e3270' in title or 'enhanced 3270' in title or 'getting started' in title:
        return 'Customization'
    elif 'troubleshoot' in title:
        return 'Diagnostics'
    elif 'deployment' in title or 'architecture' in description:
        return 'Deployment'
    elif 'situation' in title or 'workspace' in title:
        return 'Maintenance'
    else:
        return 'General'

if __name__ == '__main__':
    main()
