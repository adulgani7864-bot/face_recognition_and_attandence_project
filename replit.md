# Overview

This is a Flask web application that provides two main features: a contact form submission system and a face detection interface. The application serves as a demonstration platform combining traditional web forms with modern computer vision capabilities using MediaPipe for real-time face detection in the browser.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
The application uses server-side rendered HTML templates with inline CSS and JavaScript. The frontend consists of three main views:
- **Form Interface**: A responsive contact form with validation styling
- **Face Detection Interface**: Real-time camera feed with MediaPipe integration for face detection
- **Results Display**: Confirmation page showing submitted form data

## Backend Architecture
Built on Flask framework with a simple MVC pattern:
- **Single Application File**: All routes and logic contained in `app.py`
- **Template Rendering**: Uses Jinja2 templating engine for dynamic content
- **Form Processing**: Handles POST requests for contact form submissions
- **Static Routing**: Serves multiple page views through different endpoints

## Data Handling
- **Form Data Processing**: Captures and processes contact information (name, phone, email, address)
- **In-Memory Storage**: No persistent database - form data is only displayed on results page
- **Client-Side Camera Access**: Face detection runs entirely in the browser using MediaPipe

## Technology Stack
- **Backend**: Python Flask framework
- **Frontend**: Vanilla HTML, CSS, and JavaScript
- **Computer Vision**: MediaPipe Face Detection API via CDN
- **Development**: Debug mode enabled for local development

# External Dependencies

## JavaScript Libraries
- **MediaPipe Face Detection**: Real-time face detection in browser
- **MediaPipe Camera Utils**: Camera access and video streaming utilities
- **MediaPipe Control Utils**: UI controls for MediaPipe features
- **MediaPipe Drawing Utils**: Canvas drawing utilities for bounding boxes

## Python Dependencies
- **Flask**: Web framework for routing and template rendering

## Browser APIs
- **Camera Access**: Uses getUserMedia API for webcam functionality
- **Canvas API**: For drawing face detection bounding boxes overlay

Note: The application currently has no persistent data storage or external API integrations beyond the MediaPipe CDN services.