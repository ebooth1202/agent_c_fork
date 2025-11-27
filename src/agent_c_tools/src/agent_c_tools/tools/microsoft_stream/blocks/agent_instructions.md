# Microsoft Stream Video Capture Tool

## Overview
This tool automates the process of capturing Microsoft Stream videos by intercepting video URLs and downloading them as MP4 files.

## Process Flow
1. **Browser Launch**: Launches a browser (headless or interactive) for authentication
2. **Authentication**: Handles user authentication to Microsoft Stream
3. **URL Interception**: Intercepts SharePoint API calls to capture the direct video URL
4. **Download**: Downloads the video using yt-dlp to the specified workspace location

## When to Use
Use this tool when:
- User wants to download/capture a Microsoft Stream video
- User provides a Microsoft Stream URL
- User needs to save a Stream video as an MP4 file

## Key Features
- **Authentication Handling**: Supports both headless and interactive modes for authentication
- **SharePoint API Interception**: Automatically captures video URLs from SharePoint
- **High-Quality Download**: Uses yt-dlp for reliable video downloads
- **Workspace Integration**: Saves videos directly to workspace paths using UNC format

## Important Notes
- **Default Mode**: Interactive (non-headless) to allow manual authentication
- **Timeout**: Default 90 seconds for authentication - user must complete login within this time
- **Path Format**: Videos are saved using UNC paths (//workspace/path/filename.mp4)
- **Default Location**: If no path specified, saves to //project/videos/{timestamp}.mp4
- **Browser Window**: A browser window will open for authentication unless headless mode is enabled

## Usage Guidelines
- Always inform the user that a browser window will open for authentication
- Remind users to complete login within the timeout period
- Use the default interactive mode unless the user specifically requests headless operation
- Verify the output path with the user before proceeding
- The browser can be kept open for debugging with the `keep_open` parameter
