#!/usr/bin/env python3
"""
PDF Content Extraction Script for OMEGAMON on z/OS Documentation
Extracts and organizes content from tmsz63fp2_multitenancy.pdf
"""

import os
import re

# Create research directory if it doesn't exist
os.makedirs('./research', exist_ok=True)

# Try multiple PDF libraries for best results
pdf_text = ""
pdf_file = "tmsz63fp2_multitenancy.pdf"

# Try pdfplumber first (most reliable)
try:
    import pdfplumber
    print("Using pdfplumber for extraction...")
    with pdfplumber.open(pdf_file) as pdf:
        print(f"Total pages: {len(pdf.pages)}")
        for i, page in enumerate(pdf.pages):
            print(f"Extracting page {i+1}/{len(pdf.pages)}...")
            text = page.extract_text()
            if text:
                pdf_text += f"\n\n{'='*80}\n"
                pdf_text += f"PAGE {i+1}\n"
                pdf_text += f"{'='*80}\n\n"
                pdf_text += text
    print("Extraction with pdfplumber successful!")
except ImportError:
    print("pdfplumber not available, trying PyPDF2...")
    try:
        import PyPDF2
        with open(pdf_file, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            print(f"Total pages: {len(pdf_reader.pages)}")
            for i, page in enumerate(pdf_reader.pages):
                print(f"Extracting page {i+1}/{len(pdf_reader.pages)}...")
                text = page.extract_text()
                if text:
                    pdf_text += f"\n\n{'='*80}\n"
                    pdf_text += f"PAGE {i+1}\n"
                    pdf_text += f"{'='*80}\n\n"
                    pdf_text += text
        print("Extraction with PyPDF2 successful!")
    except ImportError:
        print("PyPDF2 not available, trying pypdf...")
        try:
            from pypdf import PdfReader
            reader = PdfReader(pdf_file)
            print(f"Total pages: {len(reader.pages)}")
            for i, page in enumerate(reader.pages):
                print(f"Extracting page {i+1}/{len(reader.pages)}...")
                text = page.extract_text()
                if text:
                    pdf_text += f"\n\n{'='*80}\n"
                    pdf_text += f"PAGE {i+1}\n"
                    pdf_text += f"{'='*80}\n\n"
                    pdf_text += text
            print("Extraction with pypdf successful!")
        except ImportError:
            print("ERROR: No PDF library available. Please install pdfplumber, PyPDF2, or pypdf")
            exit(1)

if not pdf_text:
    print("ERROR: No text extracted from PDF")
    exit(1)

print(f"\nTotal extracted text length: {len(pdf_text)} characters")

# Analyze content and identify key sections
print("\nAnalyzing content for key sections...")

# Define keywords for each section
section_keywords = {
    'INSTALLATION': [
        'install', 'installation', 'setup', 'prerequisite', 'requirement',
        'installing', 'install process', 'system requirements'
    ],
    'CUSTOMIZATION': [
        'customiz', 'custom', 'configur', 'parameter', 'setting', 'option',
        'tailor', 'modify', 'personalize', 'adapt'
    ],
    'DEPLOYMENT': [
        'deploy', 'implementation', 'rollout', 'distribution', 'activate',
        'enable', 'start', 'launch', 'production'
    ],
    'MAINTENANCE': [
        'maintain', 'maintenance', 'update', 'upgrade', 'patch', 'service',
        'support', 'manage', 'administration', 'housekeeping'
    ],
    'DIAGNOSTICS': [
        'diagnos', 'troubleshoot', 'debug', 'trace', 'log', 'error',
        'problem', 'issue', 'resolve', 'fix', 'monitor'
    ],
    'MULTITENANCY': [
        'multitenant', 'multi-tenant', 'tenant', 'isolation', 'shared',
        'multiple', 'separate'
    ],
    'OMEGAMON': [
        'omegamon', 'omega', 'monitoring', 'performance', 'z/os'
    ]
}

# Create organized output with section markers
output = []
output.append("="*100)
output.append("EXTRACTED CONTENT FROM: tmsz63fp2_multitenancy.pdf")
output.append("DOCUMENT: OMEGAMON on z/OS - Multitenancy Documentation")
output.append(f"Extraction Date: Fri Oct 03 2025")
output.append("="*100)
output.append("\n")

# Add table of contents based on detected sections
output.append("\n" + "="*100)
output.append("CONTENT ANALYSIS - DETECTED SECTIONS")
output.append("="*100 + "\n")

section_mentions = {}
for section, keywords in section_keywords.items():
    count = 0
    for keyword in keywords:
        count += len(re.findall(keyword, pdf_text.lower()))
    section_mentions[section] = count
    if count > 0:
        output.append(f"✓ {section}: {count} keyword mentions detected")
    else:
        output.append(f"  {section}: No direct mentions found")

output.append("\n")

# Add the full extracted text
output.append("\n" + "="*100)
output.append("FULL EXTRACTED CONTENT")
output.append("="*100 + "\n")
output.append(pdf_text)

# Add section markers throughout the text
output.append("\n\n" + "="*100)
output.append("CONTENT ORGANIZED BY TOPIC AREAS")
output.append("="*100 + "\n")

# Split text into lines for analysis
lines = pdf_text.split('\n')
current_section = "GENERAL"
organized_content = {key: [] for key in section_keywords.keys()}
organized_content['GENERAL'] = []

for line in lines:
    line_lower = line.lower()
    matched_section = None
    
    # Check which section this line belongs to
    for section, keywords in section_keywords.items():
        for keyword in keywords:
            if keyword in line_lower:
                matched_section = section
                break
        if matched_section:
            break
    
    if matched_section:
        organized_content[matched_section].append(line)
    else:
        organized_content['GENERAL'].append(line)

# Output organized sections
for section in ['INSTALLATION', 'CUSTOMIZATION', 'DEPLOYMENT', 'MAINTENANCE', 
                'DIAGNOSTICS', 'MULTITENANCY', 'OMEGAMON', 'GENERAL']:
    if section in organized_content and organized_content[section]:
        output.append(f"\n\n{'#'*100}")
        output.append(f"SECTION: {section}")
        output.append(f"{'#'*100}\n")
        output.append('\n'.join(organized_content[section]))

# Write to file
final_output = '\n'.join(output)
output_file = './research/pdf_content.txt'

with open(output_file, 'w', encoding='utf-8') as f:
    f.write(final_output)

print(f"\n✓ Content successfully extracted and organized!")
print(f"✓ Output saved to: {output_file}")
print(f"✓ Total output size: {len(final_output)} characters")
print(f"\nSection summary:")
for section, count in sorted(section_mentions.items(), key=lambda x: x[1], reverse=True):
    if count > 0:
        print(f"  - {section}: {count} mentions")
