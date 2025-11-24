# Vietnam Travel Web App - System Requirements

## 1. Project Overview

**Project Name:** Vietnam Travel Companion  
**Purpose:** A web application to build excitement and provide information for a group trip to Vietnam  
**Travel Dates:** March 3, 2025 - March 18, 2025  
**Key Destinations:** Ho Chi Minh City (start) → Hanoi (end)  
**Technology Stack:** Python, Streamlit, uv (package manager)

---

## 2. Functional Requirements

### 2.1 Home Page - Countdown & Weather

#### 2.1.1 Countdown Timer
- **FR-1.1:** Display a real-time countdown showing days remaining until March 3, 2025
- **FR-1.2:** Countdown should be prominently displayed and visually engaging
- **FR-1.3:** Show the exact travel dates (March 3 - March 18, 2025)

#### 2.1.2 Weather Forecast
- **FR-1.4:** Display weather forecasts for Ho Chi Minh City and Hanoi
- **FR-1.5:** Show weather for the duration of the trip (March 3-18, 2025)
- **FR-1.6:** Include temperature, conditions, and relevant weather icons
- **FR-1.7:** Update weather data regularly (at least daily)

### 2.2 Image Gallery Page - Interactive Vietnam Map

#### 2.2.1 Image Display
- **FR-2.1:** Display a cycling carousel/slideshow of Vietnam images
- **FR-2.2:** Images should automatically cycle through at a reasonable interval
- **FR-2.3:** User can manually navigate between images (next/previous controls)
- **FR-2.4:** Images should be high-quality and representative of Vietnam destinations

#### 2.2.2 Interactive Map
- **FR-2.5:** Display an interactive map of Vietnam
- **FR-2.6:** When viewing an image, show the corresponding location on the map
- **FR-2.7:** Location markers should be clearly visible (e.g., Long Bay beach location shown when viewing Long Bay beach image)
- **FR-2.8:** Map should highlight or pin the current image location

#### 2.2.3 User Interaction
- **FR-2.9:** User can "like" or "favorite" images
- **FR-2.10:** Easy-to-use interface for marking preferred images
- **FR-2.11:** Display image metadata (location name, brief description)
- **FR-2.12:** Smooth transitions between images and map updates

### 2.3 Video Inspiration Page

#### 2.3.1 Video Integration
- **FR-3.1:** Display short-form videos from platforms (YouTube Shorts, Instagram, TikTok)
- **FR-3.2:** Scrollable/swipeable interface for browsing videos
- **FR-3.3:** All videos must be Vietnam-related content only

#### 2.3.2 Content Categories
- **FR-3.4:** Include videos about:
  - Scenery and landscapes
  - Travel guides and itineraries
  - Food and culinary experiences
  - Cultural experiences
  - Travel tips specific to Vietnam

#### 2.3.3 User Experience
- **FR-3.5:** Intuitive scrolling mechanism similar to native short-video platforms
- **FR-3.6:** Video playback controls (play/pause)
- **FR-3.7:** Option to open videos in their native platform
- **FR-3.8:** Video titles and brief descriptions visible

---

## 3. Non-Functional Requirements

### 3.1 Performance
- **NFR-1.1:** Page load time should be under 3 seconds
- **NFR-1.2:** Image transitions should be smooth (60fps target)
- **NFR-1.3:** Map updates should occur with minimal lag (<500ms)
- **NFR-1.4:** Application should be responsive on various screen sizes

### 3.2 Usability
- **NFR-2.1:** Intuitive navigation between pages
- **NFR-2.2:** Clear visual hierarchy and layout
- **NFR-2.3:** Consistent design language across all pages
- **NFR-2.4:** Accessible to users with basic computer skills

### 3.3 Reliability
- **NFR-3.1:** Weather API should gracefully handle failures
- **NFR-3.2:** Application should function offline for core features (countdown, cached images)
- **NFR-3.3:** Error messages should be user-friendly

### 3.4 Maintainability
- **NFR-4.1:** Code should be well-documented
- **NFR-4.2:** Use uv for consistent package management
- **NFR-4.3:** Modular code structure for easy updates

---

## 4. Technical Requirements

### 4.1 Development Environment
- **TR-1.1:** Python 3.9+ required
- **TR-1.2:** Streamlit framework for web interface
- **TR-1.3:** uv for package management
- **TR-1.4:** Git for version control (recommended)

### 4.2 External APIs & Services
- **TR-2.1:** Weather API (e.g., OpenWeatherMap, WeatherAPI)
- **TR-2.2:** Map service (e.g., Folium, Plotly, Google Maps API)
- **TR-2.3:** Video platform APIs or embedding (YouTube, Instagram, TikTok)
- **TR-2.4:** Image hosting solution

### 4.3 Required Libraries
- **TR-3.1:** streamlit (web framework)
- **TR-3.2:** requests (API calls)
- **TR-3.3:** folium or plotly (map visualization)
- **TR-3.4:** datetime (countdown calculations)
- **TR-3.5:** Additional libraries as needed for video embedding

---

## 5. Data Requirements

### 5.1 Image Data
- **DR-1.1:** Collection of Vietnam images with location metadata
- **DR-1.2:** GPS coordinates for each image location
- **DR-1.3:** Image titles and descriptions

### 5.2 Location Data
- **DR-2.1:** Geographic coordinates for Ho Chi Minh City
- **DR-2.2:** Geographic coordinates for Hanoi
- **DR-2.3:** Coordinates for featured locations (beaches, landmarks, etc.)

### 5.3 Video Data
- **DR-3.1:** Curated list of Vietnam-related video URLs
- **DR-3.2:** Video categories/tags
- **DR-3.3:** Video metadata (title, platform, category)

---

## 6. User Interface Requirements

### 6.1 Navigation
- **UI-1.1:** Clear menu/sidebar for page navigation
- **UI-1.2:** Three main pages: Home (Countdown), Gallery (Map), Videos
- **UI-1.3:** Consistent navigation across all pages

### 6.2 Design
- **UI-2.1:** Vietnam-themed color scheme (consider red/yellow from flag, tropical colors)
- **UI-2.2:** Responsive design for desktop and mobile
- **UI-2.3:** Clear call-to-action buttons
- **UI-2.4:** Visual indicators for interactive elements

---

## 7. Constraints

### 7.1 Budget
- **C-1.1:** Hobby project with minimal/no budget
- **C-1.2:** Prefer free-tier APIs and services
- **C-1.3:** Open-source libraries preferred

### 7.2 Timeline
- **C-2.1:** Must be completed before March 3, 2025
- **C-2.2:** Time for testing and refinement needed

### 7.3 Technical Constraints
- **C-3.1:** Limited by Streamlit's capabilities
- **C-3.2:** API rate limits for free-tier services
- **C-3.3:** Video embedding may be limited by platform policies

---

## 8. Future Enhancements (Optional)

- **FE-1:** Itinerary planning page
- **FE-2:** Expense tracker for the trip
- **FE-3:** Packing list checklist
- **FE-4:** Group chat or comment system
- **FE-5:** Photo upload functionality during the trip
- **FE-6:** Post-trip photo gallery

---

## 9. Success Criteria

The project will be considered successful if:
1. Countdown displays correctly and counts down to March 3, 2025
2. Weather forecasts are accurate and update regularly
3. Image gallery displays Vietnam photos with correct map locations
4. Users can easily identify where each photo was taken
5. Video page displays Vietnam-related content from short-form video platforms
6. All pages are accessible and user-friendly
7. Group members are excited and engaged with the application

---

## 10. Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Weather API downtime | Medium | Cache last known forecast, use backup API |
| Video embedding restrictions | High | Use multiple platforms, provide direct links as fallback |
| Map rendering issues | Medium | Test early, have static map fallback |
| Image storage limitations | Low | Compress images, use efficient hosting |
| Development time overrun | Medium | Prioritize core features, MVP approach |