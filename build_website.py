#!/usr/bin/env python3
"""
Build the complete OMEGAMON on z/OS interactive website
"""

import os
import json
import re
import urllib.request
import urllib.error
from pathlib import Path

# Create directory structure
def create_directories():
    """Create all necessary directories for the website"""
    directories = [
        './final',
        './final/css',
        './final/js',
        './final/images',
        './final/images/logo',
        './final/images/diagrams',
        './final/images/screenshots',
        './final/assets',
        './final/assets/videos'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    print("✓ Created directory structure")

# Download owl logo
def download_owl_logo():
    """Download owl logo from search results"""
    # Using the transparent PNG owl logo from search results
    logo_url = "https://png.pngtree.com/png-clipart/20231114/original/pngtree-yellow-owl-logo-icon-vector-illustrations-png-image_13541437.png"
    logo_path = './final/images/logo/owl-logo.png'
    
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        req = urllib.request.Request(logo_url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as response:
            with open(logo_path, 'wb') as f:
                f.write(response.read())
        print(f"✓ Downloaded owl logo to {logo_path}")
        return True
    except Exception as e:
        print(f"⚠ Could not download owl logo: {e}")
        return False

# Read research files
def read_video_links():
    """Read and parse video links"""
    with open('./research/video_links.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    videos = []
    # Parse video entries - updated pattern for actual format
    pattern = r'(\d+)\.\s+(.+?)\n\s+URL:\s*(.+?)\n\s+Duration:\s*(.+?)\n.*?Description:\s*(.+?)(?=\n\n\d+\.|\Z)'
    matches = re.findall(pattern, content, re.DOTALL)
    
    for match in matches:
        videos.append({
            'number': match[0].strip(),
            'title': match[1].strip(),
            'url': match[2].strip(),
            'duration': match[3].strip(),
            'description': match[4].strip().split('\n')[0]  # Get first line of description
        })
    
    print(f"✓ Parsed {len(videos)} videos")
    return videos

def read_documentation_links():
    """Read and parse documentation links"""
    with open('./research/documentation_links.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    docs = []
    # Parse documentation entries - updated pattern for actual format
    pattern = r'(\d+)\.\s+(.+?)\n\s+URL:\s*(.+?)\n\s+Description:\s*(.+?)(?=\n\n\d+\.|\n====|$)'
    matches = re.findall(pattern, content, re.DOTALL)
    
    for match in matches:
        docs.append({
            'number': match[0].strip(),
            'title': match[1].strip(),
            'url': match[2].strip(),
            'description': match[3].strip().split('\n')[0]  # Get first line of description
        })
    
    print(f"✓ Parsed {len(docs)} documentation links")
    return docs

def read_images_metadata():
    """Read and parse images metadata"""
    with open('./research/images_metadata.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    images = []
    # Parse image entries - updated pattern for actual format
    pattern = r'(\d+)\.\s+(.+?)\n\s+URL:\s*(.+?)\n.*?(?:Dimensions:\s*(.+?)\n)?.*?Description:\s*(.+?)(?:\n\s+Usage:\s*(.+?))?(?=\n\n\d+\.|\n====|$)'
    matches = re.findall(pattern, content, re.DOTALL)
    
    for match in matches:
        images.append({
            'number': match[0].strip(),
            'title': match[1].strip(),
            'url': match[2].strip(),
            'dimensions': match[3].strip() if match[3] else '',
            'description': match[4].strip().split('\n')[0],  # Get first line of description
            'usage': match[5].strip() if match[5] else ''
        })
    
    print(f"✓ Parsed {len(images)} images")
    return images

# Generate HTML
def generate_html(videos, docs, images):
    """Generate the main HTML file"""
    
    # Extract YouTube video IDs
    def get_youtube_id(url):
        patterns = [
            r'youtube\.com/watch\?v=([^&]+)',
            r'youtu\.be/([^?]+)',
            r'youtube\.com/embed/([^?]+)'
        ]
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        return None
    
    html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="OMEGAMON on z/OS - Complete Systems Programming Guide covering installation, customization, deployment, maintenance, and diagnostics">
    <meta name="keywords" content="OMEGAMON, z/OS, IBM, Systems Programming, Multi-tenancy, Monitoring">
    <meta name="author" content="zSYSPROG">
    <title>OMEGAMON on z/OS - Systems Programming Guide</title>
    <link rel="stylesheet" href="./css/styles.css">
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body>
    <!-- Navigation -->
    <nav id="main-nav" class="fixed top-0 left-0 right-0 bg-gradient-to-r from-blue-900 to-blue-800 shadow-lg z-50">
        <div class="container mx-auto px-4">
            <div class="flex items-center justify-between h-16">
                <div class="flex items-center space-x-3">
                    <a href="#home" class="flex items-center space-x-2">
                        <img src="./images/logo/owl-logo.png" alt="zSYSPROG Logo" class="h-10 w-10 object-contain" onerror="this.style.display='none'">
                        <span class="text-white font-bold text-xl">OMEGAMON z/OS</span>
                    </a>
                </div>
                
                <!-- Desktop Navigation -->
                <div class="hidden md:flex space-x-1">
                    <a href="#home" class="nav-link text-white px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition">Home</a>
                    <a href="#installation" class="nav-link text-white px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition">Installation</a>
                    <a href="#customization" class="nav-link text-white px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition">Customization</a>
                    <a href="#deployment" class="nav-link text-white px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition">Deployment</a>
                    <a href="#maintenance" class="nav-link text-white px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition">Maintenance</a>
                    <a href="#diagnostics" class="nav-link text-white px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition">Diagnostics</a>
                    <a href="#multi-tenancy" class="nav-link text-white px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition">Multi-Tenancy</a>
                    <a href="#resources" class="nav-link text-white px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition">Resources</a>
                </div>
                
                <!-- Mobile menu button -->
                <button id="mobile-menu-button" class="md:hidden text-white p-2">
                    <svg class="h-6 w-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path>
                    </svg>
                </button>
            </div>
            
            <!-- Mobile Navigation -->
            <div id="mobile-menu" class="hidden md:hidden pb-4">
                <a href="#home" class="block text-white px-3 py-2 rounded-md text-base font-medium hover:bg-blue-700">Home</a>
                <a href="#installation" class="block text-white px-3 py-2 rounded-md text-base font-medium hover:bg-blue-700">Installation</a>
                <a href="#customization" class="block text-white px-3 py-2 rounded-md text-base font-medium hover:bg-blue-700">Customization</a>
                <a href="#deployment" class="block text-white px-3 py-2 rounded-md text-base font-medium hover:bg-blue-700">Deployment</a>
                <a href="#maintenance" class="block text-white px-3 py-2 rounded-md text-base font-medium hover:bg-blue-700">Maintenance</a>
                <a href="#diagnostics" class="block text-white px-3 py-2 rounded-md text-base font-medium hover:bg-blue-700">Diagnostics</a>
                <a href="#multi-tenancy" class="block text-white px-3 py-2 rounded-md text-base font-medium hover:bg-blue-700">Multi-Tenancy</a>
                <a href="#resources" class="block text-white px-3 py-2 rounded-md text-base font-medium hover:bg-blue-700">Resources</a>
            </div>
        </div>
    </nav>

    <!-- Hero Section -->
    <section id="home" class="hero-section pt-24 pb-16 bg-gradient-to-br from-blue-50 to-gray-100">
        <div class="container mx-auto px-4">
            <div class="text-center mb-12">
                <h1 class="text-5xl md:text-6xl font-bold text-gray-900 mb-4">
                    OMEGAMON on z/OS
                </h1>
                <h2 class="text-2xl md:text-3xl text-gray-700 mb-6">
                    Complete Systems Programming Guide
                </h2>
                <p class="text-xl text-gray-600 max-w-4xl mx-auto">
                    Master installation, customization, deployment, maintenance, and diagnostics of OMEGAMON monitoring tools from a Systems Programmer perspective
                </p>
            </div>
            
            <!-- Hero Image -->
            <div class="max-w-5xl mx-auto mb-12">
                <img src="https://www.ibm.com/content/dam/connectedassets-adobe-cms/worldwide-content/creative-assets/s-migr/ul/g/6c/c7/omegamon-for-zos-leadspace.component.xl.ts=1713445262450.png/content/adobe-cms/us/en/products/z-omegamon-ai-zos/_jcr_content/root/leadspace_container/leadspace" 
                     alt="OMEGAMON AI for z/OS" 
                     class="w-full rounded-lg shadow-2xl"
                     onerror="this.style.display='none'">
            </div>
            
            <!-- Quick Navigation Cards -->
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 max-w-6xl mx-auto">
                <a href="#installation" class="card bg-white p-6 rounded-lg shadow-lg hover:shadow-xl transition transform hover:-translate-y-1">
                    <div class="text-4xl mb-4">📥</div>
                    <h3 class="text-xl font-bold text-gray-900 mb-2">Installation</h3>
                    <p class="text-gray-600">Step-by-step installation procedures using Configuration Manager</p>
                </a>
                
                <a href="#customization" class="card bg-white p-6 rounded-lg shadow-lg hover:shadow-xl transition transform hover:-translate-y-1">
                    <div class="text-4xl mb-4">⚙️</div>
                    <h3 class="text-xl font-bold text-gray-900 mb-2">Customization</h3>
                    <p class="text-gray-600">Configuration parameters, RACF security, and environment customization</p>
                </a>
                
                <a href="#deployment" class="card bg-white p-6 rounded-lg shadow-lg hover:shadow-xl transition transform hover:-translate-y-1">
                    <div class="text-4xl mb-4">🚀</div>
                    <h3 class="text-xl font-bold text-gray-900 mb-2">Deployment</h3>
                    <p class="text-gray-600">Deployment strategies, architecture planning, and best practices</p>
                </a>
                
                <a href="#maintenance" class="card bg-white p-6 rounded-lg shadow-lg hover:shadow-xl transition transform hover:-translate-y-1">
                    <div class="text-4xl mb-4">🔧</div>
                    <h3 class="text-xl font-bold text-gray-900 mb-2">Maintenance</h3>
                    <p class="text-gray-600">Ongoing maintenance, updates, and system health monitoring</p>
                </a>
                
                <a href="#diagnostics" class="card bg-white p-6 rounded-lg shadow-lg hover:shadow-xl transition transform hover:-translate-y-1">
                    <div class="text-4xl mb-4">🔍</div>
                    <h3 class="text-xl font-bold text-gray-900 mb-2">Diagnostics</h3>
                    <p class="text-gray-600">Troubleshooting procedures, trace configuration, and problem resolution</p>
                </a>
                
                <a href="#multi-tenancy" class="card bg-white p-6 rounded-lg shadow-lg hover:shadow-xl transition transform hover:-translate-y-1">
                    <div class="text-4xl mb-4">👥</div>
                    <h3 class="text-xl font-bold text-gray-900 mb-2">Multi-Tenancy</h3>
                    <p class="text-gray-600">Multi-tenant architecture, tenant isolation, and user management</p>
                </a>
            </div>
        </div>
    </section>

    <!-- Installation Section -->
    <section id="installation" class="section py-16 bg-white">
        <div class="container mx-auto px-4">
            <h2 class="text-4xl font-bold text-gray-900 mb-8">Installation</h2>
            
            <div class="prose max-w-none mb-8">
                <p class="text-lg text-gray-700 mb-6">
                    Complete installation procedures for OMEGAMON on z/OS, focusing on the Configuration Manager approach. 
                    The Configuration Manager simplifies the installation process and can complete OMEGAMON installation in less than 30 minutes.
                </p>
            </div>
            
            <!-- Installation Videos -->
            <div class="mb-12">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Installation Video Guides</h3>
                <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
'''
    
    # Add installation videos
    installation_videos = [v for v in videos if v['number'] in ['1', '2']]
    for video in installation_videos:
        video_id = get_youtube_id(video['url'])
        if video_id:
            html_content += f'''
                    <div class="video-container bg-gray-50 p-4 rounded-lg shadow">
                        <h4 class="font-bold text-lg mb-2">{video['title']}</h4>
                        <div class="aspect-w-16 aspect-h-9 mb-3">
                            <iframe 
                                src="https://www.youtube.com/embed/{video_id}" 
                                title="{video['title']}"
                                frameborder="0" 
                                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
                                allowfullscreen
                                class="w-full h-64 rounded">
                            </iframe>
                        </div>
                        <p class="text-sm text-gray-600 mb-2"><strong>Duration:</strong> {video['duration']}</p>
                        <p class="text-sm text-gray-700">{video['description']}</p>
                    </div>
'''
    
    html_content += '''
                </div>
            </div>
            
            <!-- Installation Documentation -->
            <div class="mb-8">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Official Documentation</h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
'''
    
    # Add installation documentation
    installation_docs = [d for d in docs if d['number'] in ['11', '12', '24']]
    for doc in installation_docs:
        html_content += f'''
                    <a href="{doc['url']}" target="_blank" rel="noopener noreferrer" 
                       class="doc-link bg-blue-50 border-l-4 border-blue-500 p-4 rounded hover:bg-blue-100 transition">
                        <h4 class="font-bold text-blue-900 mb-2">{doc['title']}</h4>
                        <p class="text-sm text-gray-700">{doc['description']}</p>
                        <span class="text-xs text-blue-600 mt-2 inline-block">View Documentation →</span>
                    </a>
'''
    
    html_content += '''
                </div>
            </div>
            
            <!-- Installation Key Steps -->
            <div class="bg-gray-50 p-6 rounded-lg">
                <h3 class="text-2xl font-bold text-gray-900 mb-4">Key Installation Steps</h3>
                <ol class="list-decimal list-inside space-y-3 text-gray-700">
                    <li class="pl-2">Review system requirements and prerequisites</li>
                    <li class="pl-2">Download and prepare IBM Z Configuration Manager</li>
                    <li class="pl-2">Configure installation parameters and security settings</li>
                    <li class="pl-2">Execute installation using Configuration Manager</li>
                    <li class="pl-2">Verify installation and perform post-installation configuration</li>
                    <li class="pl-2">Configure RACF security and access controls</li>
                    <li class="pl-2">Test monitoring agent connectivity</li>
                </ol>
            </div>
        </div>
    </section>

    <!-- Customization Section -->
    <section id="customization" class="section py-16 bg-gray-50">
        <div class="container mx-auto px-4">
            <h2 class="text-4xl font-bold text-gray-900 mb-4">Customization</h2>
            <p class="text-lg text-gray-600 mb-8">
                <strong>Note:</strong> Customization is the most prominent topic with 225 mentions in source documentation.
            </p>
            
            <div class="prose max-w-none mb-8">
                <p class="text-lg text-gray-700 mb-6">
                    This section covers configuration parameters, RACF security integration, Managed Systems Lists (MSL), 
                    tenant definitions, workspace customization, and Enhanced 3270 UI configuration.
                </p>
            </div>
            
            <!-- Tabbed Content -->
            <div class="mb-12">
                <div class="border-b border-gray-300 mb-6">
                    <nav class="flex space-x-4" role="tablist">
                        <button class="tab-button active px-4 py-2 font-medium text-blue-600 border-b-2 border-blue-600" data-tab="racf">
                            RACF Security
                        </button>
                        <button class="tab-button px-4 py-2 font-medium text-gray-600 hover:text-blue-600" data-tab="msl">
                            Managed Systems Lists
                        </button>
                        <button class="tab-button px-4 py-2 font-medium text-gray-600 hover:text-blue-600" data-tab="e3270">
                            Enhanced 3270 UI
                        </button>
                        <button class="tab-button px-4 py-2 font-medium text-gray-600 hover:text-blue-600" data-tab="workspace">
                            Workspace Config
                        </button>
                    </nav>
                </div>
                
                <!-- RACF Security Tab -->
                <div id="racf-tab" class="tab-content">
                    <h3 class="text-2xl font-bold text-gray-900 mb-4">RACF Security Configuration</h3>
                    <div class="bg-white p-6 rounded-lg shadow mb-6">
                        <h4 class="text-xl font-semibold mb-3">Key Topics</h4>
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>Enabling RACF security for OMEGAMON</li>
                            <li>RACF control authority configuration</li>
                            <li>VSAM file access security</li>
                            <li>KOMRACFX exit routine customization</li>
                            <li>RTE_SECURITY_CLASS parameter configuration</li>
                        </ul>
                    </div>
                    
                    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
'''
    
    # Add RACF documentation
    racf_docs = [d for d in docs if d['number'] in ['14', '15', '16']]
    for doc in racf_docs:
        html_content += f'''
                        <a href="{doc['url']}" target="_blank" rel="noopener noreferrer" 
                           class="doc-link bg-blue-50 border-l-4 border-blue-500 p-4 rounded hover:bg-blue-100 transition">
                            <h4 class="font-bold text-blue-900 mb-2">{doc['title']}</h4>
                            <p class="text-sm text-gray-700">{doc['description']}</p>
                            <span class="text-xs text-blue-600 mt-2 inline-block">View Documentation →</span>
                        </a>
'''
    
    html_content += '''
                    </div>
                </div>
                
                <!-- MSL Tab -->
                <div id="msl-tab" class="tab-content hidden">
                    <h3 class="text-2xl font-bold text-gray-900 mb-4">Managed Systems Lists (MSL)</h3>
                    <div class="bg-white p-6 rounded-lg shadow mb-6">
                        <h4 class="text-xl font-semibold mb-3">MSL Concepts</h4>
                        <p class="text-gray-700 mb-4">
                            Managed Systems Lists (MSL) define which monitoring agents and systems are accessible to specific users or tenants. 
                            MSLs are fundamental to implementing multi-tenancy and access control in OMEGAMON.
                        </p>
                        <h4 class="text-xl font-semibold mb-3">Key Topics</h4>
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>MSL concepts and purpose</li>
                            <li>Creating MSL using TEP (Tivoli Enterprise Portal)</li>
                            <li>MSL configuration for multi-tenancy</li>
                            <li>Best practices for MSL management</li>
                            <li>Associating MSLs with tenant definitions</li>
                        </ul>
                    </div>
                </div>
                
                <!-- Enhanced 3270 UI Tab -->
                <div id="e3270-tab" class="tab-content hidden">
                    <h3 class="text-2xl font-bold text-gray-900 mb-4">Enhanced 3270 UI Configuration</h3>
                    
                    <!-- E3270 Screenshots -->
                    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
'''
    
    # Add Enhanced 3270 UI images
    e3270_images = [img for img in images if img['number'] in ['1', '2', '3', '4']]
    for img in e3270_images:
        html_content += f'''
                        <div class="bg-white p-4 rounded-lg shadow">
                            <img src="{img['url']}" alt="{img['title']}" class="w-full rounded mb-3" loading="lazy">
                            <h4 class="font-bold text-gray-900 mb-2">{img['title']}</h4>
                            <p class="text-sm text-gray-600">{img['description']}</p>
                        </div>
'''
    
    html_content += '''
                    </div>
                    
                    <!-- E3270 Video -->
                    <div class="mb-6">
'''
    
    # Add E3270 video
    e3270_video = next((v for v in videos if v['number'] == '4'), None)
    if e3270_video:
        video_id = get_youtube_id(e3270_video['url'])
        if video_id:
            html_content += f'''
                        <div class="video-container bg-white p-4 rounded-lg shadow">
                            <h4 class="font-bold text-lg mb-2">{e3270_video['title']}</h4>
                            <div class="aspect-w-16 aspect-h-9 mb-3">
                                <iframe 
                                    src="https://www.youtube.com/embed/{video_id}" 
                                    title="{e3270_video['title']}"
                                    frameborder="0" 
                                    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
                                    allowfullscreen
                                    class="w-full h-96 rounded">
                                </iframe>
                            </div>
                            <p class="text-sm text-gray-600 mb-2"><strong>Duration:</strong> {e3270_video['duration']}</p>
                            <p class="text-sm text-gray-700">{e3270_video['description']}</p>
                        </div>
'''
    
    html_content += '''
                    </div>
                </div>
                
                <!-- Workspace Configuration Tab -->
                <div id="workspace-tab" class="tab-content hidden">
                    <h3 class="text-2xl font-bold text-gray-900 mb-4">Workspace Configuration</h3>
                    <div class="bg-white p-6 rounded-lg shadow">
                        <p class="text-gray-700 mb-4">
                            Workspace configuration allows you to customize the monitoring views and dashboards for different user roles and requirements.
                        </p>
                        <h4 class="text-xl font-semibold mb-3">Configuration Options</h4>
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>Creating custom workspaces for specific monitoring scenarios</li>
                            <li>Configuring silent first workspace for automated startup</li>
                            <li>Setting default workspaces for user roles</li>
                            <li>Managing workspace permissions and access</li>
                            <li>Exporting and importing workspace configurations</li>
                        </ul>
                    </div>
                </div>
            </div>
            
            <!-- Customization Videos -->
            <div class="mb-8">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Customization Video Guides</h3>
                <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
'''
    
    # Add customization videos
    custom_videos = [v for v in videos if v['number'] in ['3', '5']]
    for video in custom_videos:
        video_id = get_youtube_id(video['url'])
        if video_id:
            html_content += f'''
                    <div class="video-container bg-white p-4 rounded-lg shadow">
                        <h4 class="font-bold text-lg mb-2">{video['title']}</h4>
                        <div class="aspect-w-16 aspect-h-9 mb-3">
                            <iframe 
                                src="https://www.youtube.com/embed/{video_id}" 
                                title="{video['title']}"
                                frameborder="0" 
                                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
                                allowfullscreen
                                class="w-full h-64 rounded">
                            </iframe>
                        </div>
                        <p class="text-sm text-gray-600 mb-2"><strong>Duration:</strong> {video['duration']}</p>
                        <p class="text-sm text-gray-700">{video['description']}</p>
                    </div>
'''
    
    html_content += '''
                </div>
            </div>
        </div>
    </section>

    <!-- Deployment Section -->
    <section id="deployment" class="section py-16 bg-white">
        <div class="container mx-auto px-4">
            <h2 class="text-4xl font-bold text-gray-900 mb-8">Deployment</h2>
            
            <div class="prose max-w-none mb-8">
                <p class="text-lg text-gray-700 mb-6">
                    Deployment strategies, architecture planning, and cross-platform considerations for OMEGAMON on z/OS.
                </p>
            </div>
            
            <!-- Architecture Diagram -->
            <div class="mb-12 bg-gray-50 p-6 rounded-lg">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">OMEGAMON Architecture</h3>
                <div class="max-w-4xl mx-auto">
'''
    
    # Add architecture diagram
    arch_image = next((img for img in images if img['number'] == '18'), None)
    if arch_image:
        html_content += f'''
                    <img src="{arch_image['url']}" alt="{arch_image['title']}" class="w-full rounded-lg shadow-lg mb-4">
                    <p class="text-sm text-gray-600 text-center">{arch_image['description']}</p>
'''
    
    html_content += '''
                </div>
            </div>
            
            <!-- Deployment Topics -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
                <div class="bg-blue-50 p-6 rounded-lg">
                    <h3 class="text-xl font-bold text-gray-900 mb-4">Key Deployment Topics</h3>
                    <ul class="list-disc list-inside space-y-2 text-gray-700">
                        <li>OMEGAMON architecture overview</li>
                        <li>Tivoli Enterprise Monitoring Server (TEMS) deployment</li>
                        <li>Tivoli Enterprise Portal (TEP) setup</li>
                        <li>Cross-platform deployment (Linux and z/OS)</li>
                        <li>POV (Proof of Value) quick deployment</li>
                        <li>Hub TEMS configuration</li>
                    </ul>
                </div>
                
                <div class="bg-green-50 p-6 rounded-lg">
                    <h3 class="text-xl font-bold text-gray-900 mb-4">Best Practices</h3>
                    <ul class="list-disc list-inside space-y-2 text-gray-700">
                        <li>Plan your monitoring architecture before deployment</li>
                        <li>Consider scalability and growth requirements</li>
                        <li>Implement proper security controls from the start</li>
                        <li>Document your deployment configuration</li>
                        <li>Test in non-production environment first</li>
                        <li>Plan for high availability and disaster recovery</li>
                    </ul>
                </div>
            </div>
            
            <!-- Deployment Documentation -->
            <div class="mb-8">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Deployment Documentation</h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
'''
    
    # Add deployment documentation
    deploy_docs = [d for d in docs if d['number'] in ['4', '23']]
    for doc in deploy_docs:
        html_content += f'''
                    <a href="{doc['url']}" target="_blank" rel="noopener noreferrer" 
                       class="doc-link bg-blue-50 border-l-4 border-blue-500 p-4 rounded hover:bg-blue-100 transition">
                        <h4 class="font-bold text-blue-900 mb-2">{doc['title']}</h4>
                        <p class="text-sm text-gray-700">{doc['description']}</p>
                        <span class="text-xs text-blue-600 mt-2 inline-block">View Documentation →</span>
                    </a>
'''
    
    html_content += '''
                </div>
            </div>
        </div>
    </section>

    <!-- Maintenance Section -->
    <section id="maintenance" class="section py-16 bg-gray-50">
        <div class="container mx-auto px-4">
            <h2 class="text-4xl font-bold text-gray-900 mb-4">Maintenance</h2>
            <p class="text-lg text-gray-600 mb-8">
                <strong>Note:</strong> 106 maintenance-related mentions in source documentation.
            </p>
            
            <div class="prose max-w-none mb-8">
                <p class="text-lg text-gray-700 mb-6">
                    Ongoing maintenance procedures, updates, and system health monitoring for OMEGAMON on z/OS.
                </p>
            </div>
            
            <!-- Maintenance Topics -->
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
                <div class="collapsible-card bg-white p-6 rounded-lg shadow">
                    <button class="collapsible-header w-full text-left flex justify-between items-center">
                        <h3 class="text-xl font-bold text-gray-900">Regular Procedures</h3>
                        <span class="toggle-icon text-2xl">+</span>
                    </button>
                    <div class="collapsible-content hidden mt-4">
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>Daily health checks</li>
                            <li>Log file review and rotation</li>
                            <li>Performance monitoring</li>
                            <li>Alert and situation review</li>
                            <li>Workspace maintenance</li>
                        </ul>
                    </div>
                </div>
                
                <div class="collapsible-card bg-white p-6 rounded-lg shadow">
                    <button class="collapsible-header w-full text-left flex justify-between items-center">
                        <h3 class="text-xl font-bold text-gray-900">Updates & Patches</h3>
                        <span class="toggle-icon text-2xl">+</span>
                    </button>
                    <div class="collapsible-content hidden mt-4">
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>PTF (Program Temporary Fix) application</li>
                            <li>Version upgrade planning</li>
                            <li>Compatibility testing</li>
                            <li>Rollback procedures</li>
                            <li>Change management</li>
                        </ul>
                    </div>
                </div>
                
                <div class="collapsible-card bg-white p-6 rounded-lg shadow">
                    <button class="collapsible-header w-full text-left flex justify-between items-center">
                        <h3 class="text-xl font-bold text-gray-900">Optimization</h3>
                        <span class="toggle-icon text-2xl">+</span>
                    </button>
                    <div class="collapsible-content hidden mt-4">
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>Performance tuning</li>
                            <li>Resource optimization</li>
                            <li>Situation refinement</li>
                            <li>Workspace optimization</li>
                            <li>Data retention policies</li>
                        </ul>
                    </div>
                </div>
            </div>
            
            <!-- Maintenance Documentation -->
            <div class="mb-8">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Maintenance Documentation</h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
'''
    
    # Add maintenance documentation
    maint_docs = [d for d in docs if d['number'] in ['9', '25', '26']]
    for doc in maint_docs:
        html_content += f'''
                    <a href="{doc['url']}" target="_blank" rel="noopener noreferrer" 
                       class="doc-link bg-blue-50 border-l-4 border-blue-500 p-4 rounded hover:bg-blue-100 transition">
                        <h4 class="font-bold text-blue-900 mb-2">{doc['title']}</h4>
                        <p class="text-sm text-gray-700">{doc['description']}</p>
                        <span class="text-xs text-blue-600 mt-2 inline-block">View Documentation →</span>
                    </a>
'''
    
    html_content += '''
                </div>
            </div>
            
            <!-- Maintenance Videos -->
            <div class="mb-8">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Maintenance Video Guides</h3>
                <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
'''
    
    # Add maintenance videos
    maint_videos = [v for v in videos if v['number'] in ['5', '11']]
    for video in maint_videos:
        video_id = get_youtube_id(video['url'])
        if video_id:
            html_content += f'''
                    <div class="video-container bg-white p-4 rounded-lg shadow">
                        <h4 class="font-bold text-lg mb-2">{video['title']}</h4>
                        <div class="aspect-w-16 aspect-h-9 mb-3">
                            <iframe 
                                src="https://www.youtube.com/embed/{video_id}" 
                                title="{video['title']}"
                                frameborder="0" 
                                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
                                allowfullscreen
                                class="w-full h-64 rounded">
                            </iframe>
                        </div>
                        <p class="text-sm text-gray-600 mb-2"><strong>Duration:</strong> {video['duration']}</p>
                        <p class="text-sm text-gray-700">{video['description']}</p>
                    </div>
'''
    
    html_content += '''
                </div>
            </div>
        </div>
    </section>

    <!-- Diagnostics Section -->
    <section id="diagnostics" class="section py-16 bg-white">
        <div class="container mx-auto px-4">
            <h2 class="text-4xl font-bold text-gray-900 mb-4">Diagnostics</h2>
            <p class="text-lg text-gray-600 mb-8">
                <strong>Note:</strong> 87 diagnostics-related mentions in source documentation.
            </p>
            
            <div class="prose max-w-none mb-8">
                <p class="text-lg text-gray-700 mb-6">
                    Troubleshooting procedures, trace configuration, and problem resolution for OMEGAMON on z/OS.
                </p>
            </div>
            
            <!-- Common Issues -->
            <div class="mb-12">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Common Issues and Solutions</h3>
                <div class="space-y-4">
                    <div class="collapsible-card bg-gray-50 p-6 rounded-lg shadow">
                        <button class="collapsible-header w-full text-left flex justify-between items-center">
                            <h4 class="text-xl font-bold text-gray-900">Issue: First workspace does not load</h4>
                            <span class="toggle-icon text-2xl">+</span>
                        </button>
                        <div class="collapsible-content hidden mt-4">
                            <div class="space-y-3">
                                <div>
                                    <h5 class="font-semibold text-gray-900 mb-2">Symptoms:</h5>
                                    <ul class="list-disc list-inside text-gray-700">
                                        <li>Workspace fails to display on login</li>
                                        <li>Blank screen or error message</li>
                                        <li>Timeout during workspace loading</li>
                                    </ul>
                                </div>
                                <div>
                                    <h5 class="font-semibold text-gray-900 mb-2">Resolution Steps:</h5>
                                    <ol class="list-decimal list-inside text-gray-700">
                                        <li>Check TEMS connectivity and status</li>
                                        <li>Verify workspace definition exists</li>
                                        <li>Review TEP server logs for errors</li>
                                        <li>Validate user permissions and MSL assignments</li>
                                        <li>Clear browser cache and retry</li>
                                    </ol>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="collapsible-card bg-gray-50 p-6 rounded-lg shadow">
                        <button class="collapsible-header w-full text-left flex justify-between items-center">
                            <h4 class="text-xl font-bold text-gray-900">Issue: No data condition</h4>
                            <span class="toggle-icon text-2xl">+</span>
                        </button>
                        <div class="collapsible-content hidden mt-4">
                            <div class="space-y-3">
                                <div>
                                    <h5 class="font-semibold text-gray-900 mb-2">Symptoms:</h5>
                                    <ul class="list-disc list-inside text-gray-700">
                                        <li>Monitoring views show no data</li>
                                        <li>Agents appear offline or disconnected</li>
                                        <li>Historical data not available</li>
                                    </ul>
                                </div>
                                <div>
                                    <h5 class="font-semibold text-gray-900 mb-2">Resolution Steps:</h5>
                                    <ol class="list-decimal list-inside text-gray-700">
                                        <li>Verify monitoring agent status</li>
                                        <li>Check TEMS to agent connectivity</li>
                                        <li>Review agent configuration and startup parameters</li>
                                        <li>Validate data collection is enabled</li>
                                        <li>Check for network or firewall issues</li>
                                        <li>Review agent logs for errors</li>
                                    </ol>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="collapsible-card bg-gray-50 p-6 rounded-lg shadow">
                        <button class="collapsible-header w-full text-left flex justify-between items-center">
                            <h4 class="text-xl font-bold text-gray-900">Issue: Performance degradation</h4>
                            <span class="toggle-icon text-2xl">+</span>
                        </button>
                        <div class="collapsible-content hidden mt-4">
                            <div class="space-y-3">
                                <div>
                                    <h5 class="font-semibold text-gray-900 mb-2">Symptoms:</h5>
                                    <ul class="list-disc list-inside text-gray-700">
                                        <li>Slow workspace loading</li>
                                        <li>Delayed data updates</li>
                                        <li>High CPU or memory usage</li>
                                    </ul>
                                </div>
                                <div>
                                    <h5 class="font-semibold text-gray-900 mb-2">Resolution Steps:</h5>
                                    <ol class="list-decimal list-inside text-gray-700">
                                        <li>Review system resource utilization</li>
                                        <li>Check for excessive situation evaluations</li>
                                        <li>Optimize workspace queries and views</li>
                                        <li>Review data retention and warehouse settings</li>
                                        <li>Consider scaling TEMS or TEP resources</li>
                                    </ol>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Troubleshooting Documentation -->
            <div class="mb-8">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Troubleshooting Documentation</h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
'''
    
    # Add diagnostics documentation
    diag_docs = [d for d in docs if d['number'] in ['17', '18', '19', '20']]
    for doc in diag_docs:
        html_content += f'''
                    <a href="{doc['url']}" target="_blank" rel="noopener noreferrer" 
                       class="doc-link bg-blue-50 border-l-4 border-blue-500 p-4 rounded hover:bg-blue-100 transition">
                        <h4 class="font-bold text-blue-900 mb-2">{doc['title']}</h4>
                        <p class="text-sm text-gray-700">{doc['description']}</p>
                        <span class="text-xs text-blue-600 mt-2 inline-block">View Documentation →</span>
                    </a>
'''
    
    html_content += '''
                </div>
            </div>
            
            <!-- Diagnostics Videos -->
            <div class="mb-8">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Troubleshooting Video Guides</h3>
                <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
'''
    
    # Add diagnostics videos
    diag_videos = [v for v in videos if v['number'] in ['19', '20']]
    for video in diag_videos:
        video_id = get_youtube_id(video['url'])
        if video_id:
            html_content += f'''
                    <div class="video-container bg-gray-50 p-4 rounded-lg shadow">
                        <h4 class="font-bold text-lg mb-2">{video['title']}</h4>
                        <div class="aspect-w-16 aspect-h-9 mb-3">
                            <iframe 
                                src="https://www.youtube.com/embed/{video_id}" 
                                title="{video['title']}"
                                frameborder="0" 
                                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
                                allowfullscreen
                                class="w-full h-64 rounded">
                            </iframe>
                        </div>
                        <p class="text-sm text-gray-600 mb-2"><strong>Duration:</strong> {video['duration']}</p>
                        <p class="text-sm text-gray-700">{video['description']}</p>
                    </div>
'''
    
    html_content += '''
                </div>
            </div>
        </div>
    </section>

    <!-- Multi-Tenancy Section -->
    <section id="multi-tenancy" class="section py-16 bg-gradient-to-br from-blue-50 to-purple-50">
        <div class="container mx-auto px-4">
            <h2 class="text-4xl font-bold text-gray-900 mb-4">Multi-Tenancy</h2>
            <p class="text-lg text-red-600 font-semibold mb-8">
                ⚠️ CRITICAL: Multi-tenancy is a major focus with 148 mentions in source documentation.
            </p>
            
            <div class="prose max-w-none mb-8">
                <p class="text-lg text-gray-700 mb-6">
                    OMEGAMON multi-tenancy enables multiple tenants to share a single OMEGAMON infrastructure while maintaining 
                    complete isolation of monitoring data and resources. This is essential for service providers and large enterprises 
                    managing multiple business units or customers.
                </p>
            </div>
            
            <!-- Multi-Tenancy Overview -->
            <div class="bg-white p-8 rounded-lg shadow-lg mb-12">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Multi-Tenancy Concepts</h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
                    <div>
                        <h4 class="text-xl font-semibold text-gray-900 mb-3">Key Concepts</h4>
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>Tenant isolation and resource separation</li>
                            <li>Managed Systems Lists (MSL)</li>
                            <li>Tenant definitions in PDS members</li>
                            <li>Tenant definitions in RACF</li>
                            <li>Silent first workspace</li>
                            <li>Cross-tenant data protection</li>
                        </ul>
                    </div>
                    <div>
                        <h4 class="text-xl font-semibold text-gray-900 mb-3">Benefits</h4>
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>Reduced infrastructure costs</li>
                            <li>Simplified administration</li>
                            <li>Enhanced security and isolation</li>
                            <li>Flexible resource allocation</li>
                            <li>Scalable multi-customer support</li>
                            <li>Centralized monitoring management</li>
                        </ul>
                    </div>
                </div>
            </div>
            
            <!-- User Types -->
            <div class="mb-12">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Multi-Tenancy User Types</h3>
                <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                    <div class="bg-white p-6 rounded-lg shadow-lg border-t-4 border-green-500">
                        <h4 class="text-xl font-bold text-gray-900 mb-3">👤 Regular Users</h4>
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>Access limited to assigned tenant resources only</li>
                            <li>Cannot view other tenants' data</li>
                            <li>Standard monitoring capabilities</li>
                            <li>Read-only access to most configurations</li>
                        </ul>
                    </div>
                    
                    <div class="bg-white p-6 rounded-lg shadow-lg border-t-4 border-blue-500">
                        <h4 class="text-xl font-bold text-gray-900 mb-3">⚡ Power Users</h4>
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>Extended privileges within their tenant</li>
                            <li>Can manage situations and workspaces</li>
                            <li>Still restricted to tenant boundaries</li>
                            <li>Can create and modify monitoring views</li>
                        </ul>
                    </div>
                    
                    <div class="bg-white p-6 rounded-lg shadow-lg border-t-4 border-purple-500">
                        <h4 class="text-xl font-bold text-gray-900 mb-3">👑 Super Users</h4>
                        <ul class="list-disc list-inside space-y-2 text-gray-700">
                            <li>Full access across all tenants</li>
                            <li>Administrative capabilities</li>
                            <li>Typically system programmers or administrators</li>
                            <li>Can manage tenant definitions and MSLs</li>
                        </ul>
                    </div>
                </div>
            </div>
            
            <!-- Configuration Steps -->
            <div class="bg-white p-8 rounded-lg shadow-lg mb-12">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Multi-Tenancy Configuration Steps</h3>
                <div class="space-y-4">
                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">1</div>
                        <div>
                            <h4 class="font-bold text-gray-900 mb-1">Define Managed Systems Lists (MSL)</h4>
                            <p class="text-gray-700">Create MSLs that define which monitoring agents and systems belong to each tenant</p>
                        </div>
                    </div>
                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">2</div>
                        <div>
                            <h4 class="font-bold text-gray-900 mb-1">Create Tenant Definitions</h4>
                            <p class="text-gray-700">Define tenants in PDS members or RACF, associating each with appropriate MSLs</p>
                        </div>
                    </div>
                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">3</div>
                        <div>
                            <h4 class="font-bold text-gray-900 mb-1">Set Tenant Definition Location</h4>
                            <p class="text-gray-700">Configure OMEGAMON to use PDS or RACF for tenant definitions</p>
                        </div>
                    </div>
                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">4</div>
                        <div>
                            <h4 class="font-bold text-gray-900 mb-1">Enable Multi-Tenancy Mode</h4>
                            <p class="text-gray-700">Activate multi-tenancy mode in OMEGAMON configuration</p>
                        </div>
                    </div>
                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">5</div>
                        <div>
                            <h4 class="font-bold text-gray-900 mb-1">Assign Users to Tenants</h4>
                            <p class="text-gray-700">Map users to their respective tenants and assign appropriate roles</p>
                        </div>
                    </div>
                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">6</div>
                        <div>
                            <h4 class="font-bold text-gray-900 mb-1">Test and Validate</h4>
                            <p class="text-gray-700">Verify tenant isolation and access controls are working correctly</p>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Multi-Tenancy Documentation -->
            <div class="mb-8">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Multi-Tenancy Documentation</h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
'''
    
    # Add multi-tenancy documentation
    mt_docs = [d for d in docs if d['number'] in ['3', '4', '5']]
    for doc in mt_docs:
        html_content += f'''
                    <a href="{doc['url']}" target="_blank" rel="noopener noreferrer" 
                       class="doc-link bg-blue-50 border-l-4 border-blue-500 p-4 rounded hover:bg-blue-100 transition">
                        <h4 class="font-bold text-blue-900 mb-2">{doc['title']}</h4>
                        <p class="text-sm text-gray-700">{doc['description']}</p>
                        <span class="text-xs text-blue-600 mt-2 inline-block">View Documentation →</span>
                    </a>
'''
    
    html_content += '''
                </div>
            </div>
        </div>
    </section>

    <!-- Resources Section -->
    <section id="resources" class="section py-16 bg-white">
        <div class="container mx-auto px-4">
            <h2 class="text-4xl font-bold text-gray-900 mb-8">Resources and References</h2>
            
            <!-- Search Box -->
            <div class="mb-12">
                <div class="max-w-2xl mx-auto">
                    <input type="text" 
                           id="resource-search" 
                           placeholder="Search documentation, videos, and resources..." 
                           class="w-full px-6 py-4 text-lg border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none">
                </div>
            </div>
            
            <!-- IBM Official Documentation -->
            <div class="mb-12">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">IBM Official Documentation</h3>
                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4" id="documentation-grid">
'''
    
    # Add all documentation links
    for doc in docs[:10]:  # First 10 docs
        html_content += f'''
                    <a href="{doc['url']}" target="_blank" rel="noopener noreferrer" 
                       class="resource-item doc-link bg-blue-50 border-l-4 border-blue-500 p-4 rounded hover:bg-blue-100 transition"
                       data-title="{doc['title'].lower()}"
                       data-description="{doc['description'].lower()}">
                        <h4 class="font-bold text-blue-900 mb-2 text-sm">{doc['title']}</h4>
                        <p class="text-xs text-gray-700">{doc['description'][:100]}...</p>
                        <span class="text-xs text-blue-600 mt-2 inline-block">View →</span>
                    </a>
'''
    
    html_content += '''
                </div>
                <div class="text-center mt-6">
                    <button id="show-more-docs" class="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition">
                        Show More Documentation
                    </button>
                </div>
            </div>
            
            <!-- IBM Redbooks -->
            <div class="mb-12">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">IBM Redbooks</h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
'''
    
    # Add Redbooks
    redbooks = [d for d in docs if d['number'] in ['28', '29', '30']]
    for doc in redbooks:
        html_content += f'''
                    <a href="{doc['url']}" target="_blank" rel="noopener noreferrer" 
                       class="doc-link bg-red-50 border-l-4 border-red-500 p-4 rounded hover:bg-red-100 transition">
                        <h4 class="font-bold text-red-900 mb-2">{doc['title']}</h4>
                        <p class="text-sm text-gray-700">{doc['description']}</p>
                        <span class="text-xs text-red-600 mt-2 inline-block">View Redbook →</span>
                    </a>
'''
    
    html_content += '''
                </div>
            </div>
            
            <!-- Video Library -->
            <div class="mb-12">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Video Library</h3>
                <p class="text-gray-600 mb-6">
                    Complete collection of OMEGAMON training and demonstration videos. 
                    <a href="https://www.youtube.com/playlist?list=PLrS4TQFvievQM7B11qDIVOXlc_-WeEPTZ" 
                       target="_blank" 
                       rel="noopener noreferrer"
                       class="text-blue-600 hover:underline">
                        View full playlist on YouTube →
                    </a>
                </p>
                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6" id="video-grid">
'''
    
    # Add video cards (first 9)
    for video in videos[:9]:
        video_id = get_youtube_id(video['url'])
        thumbnail = f"https://i.ytimg.com/vi/{video_id}/mqdefault.jpg" if video_id else ""
        html_content += f'''
                    <div class="resource-item video-card bg-gray-50 rounded-lg shadow hover:shadow-lg transition"
                         data-title="{video['title'].lower()}"
                         data-description="{video['description'].lower()}">
                        <a href="{video['url']}" target="_blank" rel="noopener noreferrer">
                            <img src="{thumbnail}" alt="{video['title']}" class="w-full h-48 object-cover rounded-t-lg">
                            <div class="p-4">
                                <h4 class="font-bold text-gray-900 mb-2 text-sm">{video['title']}</h4>
                                <p class="text-xs text-gray-600 mb-2">Duration: {video['duration']}</p>
                                <p class="text-xs text-gray-700">{video['description'][:100]}...</p>
                            </div>
                        </a>
                    </div>
'''
    
    html_content += '''
                </div>
                <div class="text-center mt-6">
                    <button id="show-more-videos" class="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition">
                        Show More Videos
                    </button>
                </div>
            </div>
            
            <!-- Community Resources -->
            <div class="mb-12">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Community Resources</h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
'''
    
    # Add community resources
    community_docs = [d for d in docs if d['number'] in ['3', '4', '14']]
    for doc in community_docs:
        html_content += f'''
                    <a href="{doc['url']}" target="_blank" rel="noopener noreferrer" 
                       class="doc-link bg-green-50 border-l-4 border-green-500 p-4 rounded hover:bg-green-100 transition">
                        <h4 class="font-bold text-green-900 mb-2">{doc['title']}</h4>
                        <p class="text-sm text-gray-700">{doc['description']}</p>
                        <span class="text-xs text-green-600 mt-2 inline-block">Visit →</span>
                    </a>
'''
    
    html_content += '''
                </div>
            </div>
            
            <!-- Quick Reference -->
            <div class="bg-gradient-to-r from-blue-50 to-purple-50 p-8 rounded-lg">
                <h3 class="text-2xl font-bold text-gray-900 mb-6">Quick Reference</h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div>
                        <h4 class="font-bold text-gray-900 mb-3">Key Statistics</h4>
                        <ul class="space-y-2 text-gray-700">
                            <li>📚 <strong>30</strong> Official Documentation Links</li>
                            <li>🎥 <strong>30</strong> Educational Videos</li>
                            <li>🖼️ <strong>53</strong> Technical Graphics</li>
                            <li>🌐 <strong>30</strong> Web Resources</li>
                        </ul>
                    </div>
                    <div>
                        <h4 class="font-bold text-gray-900 mb-3">Content Focus</h4>
                        <ul class="space-y-2 text-gray-700">
                            <li>⚙️ Customization: <strong>225 mentions</strong> (Highest)</li>
                            <li>👥 Multi-tenancy: <strong>148 mentions</strong> (Critical)</li>
                            <li>🔧 Maintenance: <strong>106 mentions</strong></li>
                            <li>🔍 Diagnostics: <strong>87 mentions</strong></li>
                        </ul>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="bg-gradient-to-r from-gray-900 to-gray-800 text-white py-12">
        <div class="container mx-auto px-4">
            <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mb-8">
                <div>
                    <h3 class="text-xl font-bold mb-4">OMEGAMON on z/OS</h3>
                    <p class="text-gray-300">
                        Complete Systems Programming Guide for installation, customization, deployment, maintenance, and diagnostics.
                    </p>
                </div>
                <div>
                    <h3 class="text-xl font-bold mb-4">Quick Links</h3>
                    <ul class="space-y-2">
                        <li><a href="#installation" class="text-gray-300 hover:text-white transition">Installation</a></li>
                        <li><a href="#customization" class="text-gray-300 hover:text-white transition">Customization</a></li>
                        <li><a href="#deployment" class="text-gray-300 hover:text-white transition">Deployment</a></li>
                        <li><a href="#multi-tenancy" class="text-gray-300 hover:text-white transition">Multi-Tenancy</a></li>
                    </ul>
                </div>
                <div>
                    <h3 class="text-xl font-bold mb-4">Resources</h3>
                    <ul class="space-y-2">
                        <li><a href="https://www.ibm.com/docs/en/omegamon-for-zos" target="_blank" class="text-gray-300 hover:text-white transition">IBM Documentation</a></li>
                        <li><a href="https://www.youtube.com/playlist?list=PLrS4TQFvievQM7B11qDIVOXlc_-WeEPTZ" target="_blank" class="text-gray-300 hover:text-white transition">Video Playlist</a></li>
                        <li><a href="https://www.redbooks.ibm.com" target="_blank" class="text-gray-300 hover:text-white transition">IBM Redbooks</a></li>
                    </ul>
                </div>
            </div>
            <div class="border-t border-gray-700 pt-8 text-center">
                <p class="text-gray-300 mb-2">
                    <strong>Created by zSYSPROG</strong> - Systems Programming Excellence
                </p>
                <p class="text-gray-400 text-sm">
                    © 2025 OMEGAMON on z/OS Guide. All trademarks and registered trademarks are the property of their respective owners.
                </p>
            </div>
        </div>
    </footer>

    <!-- Back to Top Button -->
    <button id="back-to-top" 
            class="fixed bottom-8 right-8 bg-blue-600 text-white p-4 rounded-full shadow-lg hover:bg-blue-700 transition transform hover:scale-110 hidden">
        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 10l7-7m0 0l7 7m-7-7v18"></path>
        </svg>
    </button>

    <script src="./js/main.js"></script>
</body>
</html>'''
    
    return html_content

# Generate CSS
def generate_css():
    """Generate the main stylesheet"""
    
    css_content = '''/* OMEGAMON on z/OS - Main Stylesheet */

/* Reset and Base Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
    scroll-padding-top: 80px;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
    line-height: 1.6;
    color: #161616;
    background-color: #ffffff;
}

/* Container */
.container {
    max-width: 1280px;
    margin: 0 auto;
    padding: 0 1rem;
}

/* Typography */
h1, h2, h3, h4, h5, h6 {
    font-weight: 700;
    line-height: 1.2;
    margin-bottom: 1rem;
}

h1 {
    font-size: 3rem;
}

h2 {
    font-size: 2.5rem;
}

h3 {
    font-size: 2rem;
}

h4 {
    font-size: 1.5rem;
}

p {
    margin-bottom: 1rem;
}

/* Navigation */
#main-nav {
    transition: all 0.3s ease;
}

#main-nav.scrolled {
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.nav-link {
    position: relative;
    transition: all 0.3s ease;
}

.nav-link.active {
    background-color: rgba(255, 255, 255, 0.1);
}

.nav-link::after {
    content: '';
    position: absolute;
    bottom: 0;
    left: 50%;
    width: 0;
    height: 2px;
    background-color: #ffffff;
    transition: all 0.3s ease;
    transform: translateX(-50%);
}

.nav-link:hover::after {
    width: 80%;
}

/* Hero Section */
.hero-section {
    min-height: 600px;
}

/* Cards */
.card {
    transition: all 0.3s ease;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
}

/* Sections */
.section {
    min-height: 400px;
}

/* Video Containers */
.video-container iframe {
    width: 100%;
    min-height: 300px;
    border-radius: 0.5rem;
}

/* Documentation Links */
.doc-link {
    transition: all 0.3s ease;
    display: block;
}

.doc-link:hover {
    transform: translateX(5px);
}

/* Tabs */
.tab-button {
    cursor: pointer;
    transition: all 0.3s ease;
    border-bottom: 2px solid transparent;
}

.tab-button.active {
    color: #0062FF;
    border-bottom-color: #0062FF;
}

.tab-content {
    animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Collapsible Cards */
.collapsible-card {
    transition: all 0.3s ease;
}

.collapsible-header {
    cursor: pointer;
    transition: all 0.3s ease;
}

.collapsible-header:hover {
    color: #0062FF;
}

.collapsible-content {
    overflow: hidden;
    transition: all 0.3s ease;
}

.collapsible-content.show {
    display: block !important;
    animation: slideDown 0.3s ease;
}

@keyframes slideDown {
    from {
        opacity: 0;
        max-height: 0;
    }
    to {
        opacity: 1;
        max-height: 1000px;
    }
}

.toggle-icon {
    transition: transform 0.3s ease;
}

.toggle-icon.rotate {
    transform: rotate(45deg);
}

/* Back to Top Button */
#back-to-top {
    z-index: 40;
    transition: all 0.3s ease;
}

#back-to-top.show {
    display: block !important;
}

/* Search Box */
#resource-search {
    transition: all 0.3s ease;
}

#resource-search:focus {
    box-shadow: 0 0 0 3px rgba(0, 98, 255, 0.1);
}

/* Resource Items */
.resource-item {
    transition: all 0.3s ease;
}

.resource-item.hidden {
    display: none !important;
}

/* Video Cards */
.video-card {
    overflow: hidden;
}

.video-card img {
    transition: transform 0.3s ease;
}

.video-card:hover img {
    transform: scale(1.05);
}

/* Responsive Design */
@media (max-width: 768px) {
    h1 {
        font-size: 2rem;
    }
    
    h2 {
        font-size: 1.75rem;
    }
    
    h3 {
        font-size: 1.5rem;
    }
    
    .hero-section {
        min-height: 400px;
    }
    
    .video-container iframe {
        min-height: 200px;
    }
}

@media (max-width: 640px) {
    .container {
        padding: 0 0.75rem;
    }
    
    h1 {
        font-size: 1.75rem;
    }
    
    h2 {
        font-size: 1.5rem;
    }
}

/* Print Styles */
@media print {
    #main-nav,
    #back-to-top,
    .video-container {
        display: none;
    }
    
    .section {
        page-break-inside: avoid;
    }
}

/* Accessibility */
.sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border-width: 0;
}

/* Focus Styles */
a:focus,
button:focus,
input:focus {
    outline: 2px solid #0062FF;
    outline-offset: 2px;
}

/* Loading Animation */
@keyframes pulse {
    0%, 100% {
        opacity: 1;
    }
    50% {
        opacity: 0.5;
    }
}

.loading {
    animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}

/* Utility Classes */
.text-gradient {
    background: linear-gradient(135deg, #0062FF 0%, #4589FF 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.shadow-xl {
    box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
}

.shadow-2xl {
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
}

/* Custom Scrollbar */
::-webkit-scrollbar {
    width: 12px;
}

::-webkit-scrollbar-track {
    background: #f1f1f1;
}

::-webkit-scrollbar-thumb {
    background: #888;
    border-radius: 6px;
}

::-webkit-scrollbar-thumb:hover {
    background: #555;
}
'''
    
    return css_content

# Generate JavaScript
def generate_js():
    """Generate the main JavaScript file"""
    
    js_content = '''// OMEGAMON on z/OS - Main JavaScript

// Wait for DOM to be fully loaded
document.addEventListener('DOMContentLoaded', function() {
    
    // Mobile Menu Toggle
    const mobileMenuButton = document.getElementById('mobile-menu-button');
    const mobileMenu = document.getElementById('mobile-menu');
    
    if (mobileMenuButton && mobileMenu) {
        mobileMenuButton.addEventListener('click', function() {
            mobileMenu.classList.toggle('hidden');
        });
    }
    
    // Smooth Scrolling for Navigation Links
    const navLinks = document.querySelectorAll('a[href^="#"]');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                const navHeight = document.getElementById('main-nav').offsetHeight;
                const targetPosition = targetElement.offsetTop - navHeight - 20;
                
                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
                
                // Close mobile menu if open
                if (mobileMenu && !mobileMenu.classList.contains('hidden')) {
                    mobileMenu.classList.add('hidden');
                }
            }
        });
    });
    
    // Active Section Highlighting
    const sections = document.querySelectorAll('.section, .hero-section');
    const navLinksAll = document.querySelectorAll('.nav-link');
    
    function highlightActiveSection() {
        const scrollPosition = window.scrollY + 100;
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.offsetHeight;
            const sectionId = section.getAttribute('id');
            
            if (scrollPosition >= sectionTop && scrollPosition < sectionTop + sectionHeight) {
                navLinksAll.forEach(link => {
                    link.classList.remove('active');
                    if (link.getAttribute('href') === `#${sectionId}`) {
                        link.classList.add('active');
                    }
                });
            }
        });
    }
    
    window.addEventListener('scroll', highlightActiveSection);
    highlightActiveSection(); // Initial call
    
    // Sticky Navigation
    const nav = document.getElementById('main-nav');
    let lastScrollTop = 0;
    
    window.addEventListener('scroll', function() {
        const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
        
        if (scrollTop > 100) {
            nav.classList.add('scrolled');
        } else {
            nav.classList.remove('scrolled');
        }
        
        lastScrollTop = scrollTop;
    });
    
    // Tab Functionality
    const tabButtons = document.querySelectorAll('.tab-button');
    const tabContents = document.querySelectorAll('.tab-content');
    
    tabButtons.forEach(button => {
        button.addEventListener('click', function() {
            const tabName = this.getAttribute('data-tab');
            
            // Remove active class from all buttons
            tabButtons.forEach(btn => btn.classList.remove('active'));
            
            // Add active class to clicked button
            this.classList.add('active');
            
            // Hide all tab contents
            tabContents.forEach(content => {
                content.classList.add('hidden');
            });
            
            // Show selected tab content
            const selectedTab = document.getElementById(`${tabName}-tab`);
            if (selectedTab) {
                selectedTab.classList.remove('hidden');
            }
        });
    });
    
    // Collapsible Sections
    const collapsibleHeaders = document.querySelectorAll('.collapsible-header');
    
    collapsibleHeaders.forEach(header => {
        header.addEventListener('click', function() {
            const card = this.closest('.collapsible-card');
            const content = card.querySelector('.collapsible-content');
            const icon = this.querySelector('.toggle-icon');
            
            // Toggle content visibility
            content.classList.toggle('hidden');
            content.classList.toggle('show');
            
            // Rotate icon
            if (icon) {
                icon.classList.toggle('rotate');
                icon.textContent = content.classList.contains('hidden') ? '+' : '−';
            }
        });
    });
    
    // Back to Top Button
    const backToTopButton = document.getElementById('back-to-top');
    
    if (backToTopButton) {
        window.addEventListener('scroll', function() {
            if (window.pageYOffset > 300) {
                backToTopButton.classList.remove('hidden');
                backToTopButton.classList.add('show');
            } else {
                backToTopButton.classList.add('hidden');
                backToTopButton.classList.remove('show');
            }
        });
        
        backToTopButton.addEventListener('click', function() {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }
    
    // Search Functionality
    const searchInput = document.getElementById('resource-search');
    
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase().trim();
            const resourceItems = document.querySelectorAll('.resource-item');
            
            resourceItems.forEach(item => {
                const title = item.getAttribute('data-title') || '';
                const description = item.getAttribute('data-description') || '';
                const text = item.textContent.toLowerCase();
                
                if (searchTerm === '' || 
                    title.includes(searchTerm) || 
                    description.includes(searchTerm) || 
                    text.includes(searchTerm)) {
                    item.classList.remove('hidden');
                } else {
                    item.classList.add('hidden');
                }
            });
        });
    }
    
    // Show More Documentation
    const showMoreDocsButton = document.getElementById('show-more-docs');
    const documentationGrid = document.getElementById('documentation-grid');
    let docsExpanded = false;
    
    if (showMoreDocsButton && documentationGrid) {
        showMoreDocsButton.addEventListener('click', function() {
            docsExpanded = !docsExpanded;
            
            if (docsExpanded) {
                // Show all documentation items
                const hiddenDocs = documentationGrid.querySelectorAll('.doc-link.hidden');
                hiddenDocs.forEach(doc => doc.classList.remove('hidden'));
                this.textContent = 'Show Less Documentation';
            } else {
                // Hide extra documentation items
                const allDocs = documentationGrid.querySelectorAll('.doc-link');
                allDocs.forEach((doc, index) => {
                    if (index >= 10) {
                        doc.classList.add('hidden');
                    }
                });
                this.textContent = 'Show More Documentation';
            }
        });
    }
    
    // Show More Videos
    const showMoreVideosButton = document.getElementById('show-more-videos');
    const videoGrid = document.getElementById('video-grid');
    let videosExpanded = false;
    
    if (showMoreVideosButton && videoGrid) {
        showMoreVideosButton.addEventListener('click', function() {
            videosExpanded = !videosExpanded;
            
            if (videosExpanded) {
                // Show all video items
                const hiddenVideos = videoGrid.querySelectorAll('.video-card.hidden');
                hiddenVideos.forEach(video => video.classList.remove('hidden'));
                this.textContent = 'Show Less Videos';
            } else {
                // Hide extra video items
                const allVideos = videoGrid.querySelectorAll('.video-card');
                allVideos.forEach((video, index) => {
                    if (index >= 9) {
                        video.classList.add('hidden');
                    }
                });
                this.textContent = 'Show More Videos';
            }
        });
    }
    
    // Lazy Loading for Images
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    if (img.dataset.src) {
                        img.src = img.dataset.src;
                        img.removeAttribute('data-src');
                    }
                    observer.unobserve(img);
                }
            });
        });
        
        const lazyImages = document.querySelectorAll('img[data-src]');
        lazyImages.forEach(img => imageObserver.observe(img));
    }
    
    // External Link Handling
    const externalLinks = document.querySelectorAll('a[target="_blank"]');
    externalLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            // Add analytics or tracking here if needed
            console.log('External link clicked:', this.href);
        });
    });
    
    // Keyboard Navigation
    document.addEventListener('keydown', function(e) {
        // Press 'Escape' to close mobile menu
        if (e.key === 'Escape' && mobileMenu && !mobileMenu.classList.contains('hidden')) {
            mobileMenu.classList.add('hidden');
        }
        
        // Press 'Home' to scroll to top
        if (e.key === 'Home' && e.ctrlKey) {
            e.preventDefault();
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        }
    });
    
    // Performance Monitoring
    if ('performance' in window) {
        window.addEventListener('load', function() {
            const perfData = window.performance.timing;
            const pageLoadTime = perfData.loadEventEnd - perfData.navigationStart;
            console.log('Page load time:', pageLoadTime + 'ms');
        });
    }
    
    // Console Welcome Message
    console.log('%c OMEGAMON on z/OS - Systems Programming Guide ', 
                'background: #0062FF; color: white; font-size: 16px; padding: 10px;');
    console.log('%c Created by zSYSPROG ', 
                'background: #2D2D2D; color: white; font-size: 12px; padding: 5px;');
    
});

// Utility Functions
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function throttle(func, limit) {
    let inThrottle;
    return function() {
        const args = arguments;
        const context = this;
        if (!inThrottle) {
            func.apply(context, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}
'''
    
    return js_content

# Main execution
def main():
    print("=" * 80)
    print("OMEGAMON on z/OS Website Builder")
    print("=" * 80)
    print()
    
    # Create directories
    create_directories()
    
    # Download owl logo
    download_owl_logo()
    
    # Read research files
    print("\nReading research files...")
    videos = read_video_links()
    docs = read_documentation_links()
    images = read_images_metadata()
    
    # Generate website files
    print("\nGenerating website files...")
    
    html_content = generate_html(videos, docs, images)
    with open('./final/index.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    print("✓ Generated index.html")
    
    css_content = generate_css()
    with open('./final/css/styles.css', 'w', encoding='utf-8') as f:
        f.write(css_content)
    print("✓ Generated styles.css")
    
    js_content = generate_js()
    with open('./final/js/main.js', 'w', encoding='utf-8') as f:
        f.write(js_content)
    print("✓ Generated main.js")
    
    print("\n" + "=" * 80)
    print("✅ Website build complete!")
    print("=" * 80)
    print("\nGenerated files:")
    print("  - ./final/index.html")
    print("  - ./final/css/styles.css")
    print("  - ./final/js/main.js")
    print("  - ./final/images/logo/owl-logo.png")
    print("\nTo view the website, open ./final/index.html in a web browser")
    print()

if __name__ == '__main__':
    main()
