# Enterprise Knowledge Assistant - UI Design Specification

## Design Philosophy

**Target Users:** Business professionals, HR teams, compliance officers, executives
**Design Language:** Microsoft Copilot / Confluence / Notion style
**Principles:** Minimalist, professional, corporate, trustworthy

---

## Color Palette

### Primary Colors
- **Background**: `#fafafa` (Light gray, reduces eye strain)
- **Surface**: `#ffffff` (Pure white for cards and panels)
- **Primary Blue**: `#2563eb` (Professional blue for CTAs and accents)
- **Primary Blue Hover**: `#1d4ed8` (Darker blue for hover states)

### Text Colors
- **Heading**: `#111827` (Near black, high contrast)
- **Body**: `#374151` (Dark gray, readable)
- **Secondary**: `#6b7280` (Medium gray for metadata)
- **Tertiary**: `#9ca3af` (Light gray for placeholders)

### Border Colors
- **Primary**: `#e5e7eb` (Subtle borders)
- **Secondary**: `#d1d5db` (Slightly darker borders)
- **Hover**: `#d1d5db` (Interactive element borders)

### Semantic Colors
- **Error Background**: `#fef2f2`
- **Error Border**: `#fecaca`
- **Error Text**: `#991b1b`

---

## Typography

### Font Family
```css
-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif
```
System fonts for native feel across platforms

### Font Sizes
- **Header Title**: 18px (600 weight)
- **Header Subtitle**: 13px (400 weight)
- **Panel Title**: 16px (600 weight)
- **Body Text**: 14px (400 weight)
- **Small Text**: 13px (400 weight)
- **Sidebar Labels**: 12px (600 weight, uppercase)

### Line Heights
- **Body**: 1.7 (comfortable reading)
- **Compact**: 1.6 (for source previews)
- **Tight**: 1.2 (for headers)

---

## Layout Structure

```
┌─────────────────────────────────────────────────────────────┐
│ HEADER (White, 1px border)                                  │
│ ┌─────┐ Enterprise Knowledge Assistant                      │
│ │ 🔲 │ Search and get answers from company documents        │
│ └─────┘                                                      │
├──────────┬──────────────────────────────────────────────────┤
│          │                                                   │
│ SIDEBAR  │ MAIN CONTENT                                     │
│ (240px)  │                                                   │
│          │ ┌─────────────────────────────────────────────┐  │
│ Recent   │ │ 🔍 Search Input                             │  │
│ Searches │ │ Ask a question about...          [Search]   │  │
│          │ └─────────────────────────────────────────────┘  │
│ • Query1 │                                                   │
│ • Query2 │ ┌─────────────────────────────────────────────┐  │
│          │ │ Answer                                      │  │
│ Document │ │ ─────────────────────────────────────────── │  │
│ Categories│ │ The remote work policy states...           │  │
│          │ │ Employees may work remotely up to 3 days... │  │
│ • HR     │ └─────────────────────────────────────────────┘  │
│ • Security│                                                  │
│ • Eng    │ ┌─────────────────────────────────────────────┐  │
│          │ │ Sources                                     │  │
│          │ │ ─────────────────────────────────────────── │  │
│          │ │ ┌─────────────────────────────────────────┐ │  │
│          │ │ │ 📄 hr_leave_policy.txt                  │ │  │
│          │ │ │ Remote work is permitted for up to...   │ │  │
│          │ │ └─────────────────────────────────────────┘ │  │
│          │ └─────────────────────────────────────────────┘  │
│          │                                                   │
└──────────┴───────────────────────────────────────────────────┘
```

---

## Component Specifications

### 1. Header
**Purpose:** Brand identity and context

**Specifications:**
- Height: Auto (padding: 20px 32px)
- Background: `#ffffff`
- Border: 1px solid `#e5e7eb` (bottom only)
- Logo: 24x24px blue icon
- Title: 18px, 600 weight, `#111827`
- Subtitle: 13px, 400 weight, `#6b7280`

**Layout:**
- Horizontal flex layout
- Logo + text aligned left
- Max width: 1400px centered

---

### 2. Sidebar
**Purpose:** Navigation and context

**Specifications:**
- Width: 240px (fixed)
- Background: `#ffffff`
- Border: 1px solid `#e5e7eb` (right only)
- Padding: 24px 16px

**Sections:**
1. **Recent Searches**
   - Section title: 12px, uppercase, `#6b7280`
   - Items: 13px, `#374151`
   - Hover: `#f3f4f6` background
   - Icon: 16x16px clock icon

2. **Document Categories**
   - Section title: 12px, uppercase, `#6b7280`
   - Items: 13px, `#374151`
   - Dot indicator: 6px circle, `#2563eb`

**Responsive:**
- Hidden on screens < 1024px

---

### 3. Search Section
**Purpose:** Primary user input

**Specifications:**
- **Input Field:**
  - Padding: 12px 16px 12px 48px
  - Font: 14px
  - Border: 1px solid `#d1d5db`
  - Border radius: 8px
  - Focus: Blue border + shadow
  - Icon: 20x20px search icon at left

- **Search Button:**
  - Padding: 12px 24px
  - Font: 14px, 500 weight
  - Background: `#2563eb`
  - Color: `#ffffff`
  - Border radius: 8px
  - Hover: `#1d4ed8`

**Layout:**
- Horizontal flex
- Input takes remaining space
- 12px gap between elements

---

### 4. Answer Panel
**Purpose:** Display AI-generated answer

**Specifications:**
- Background: `#ffffff`
- Border: 1px solid `#e5e7eb`
- Border radius: 8px
- Padding: 24px

**Title:**
- Font: 16px, 600 weight
- Color: `#111827`
- Bottom border: 1px solid `#f3f4f6`
- Padding bottom: 12px

**Content:**
- Font: 14px, 400 weight
- Color: `#374151`
- Line height: 1.7
- Paragraphs: 12px margin bottom

---

### 5. Sources Panel
**Purpose:** Show document references

**Specifications:**
- Background: `#ffffff`
- Border: 1px solid `#e5e7eb`
- Border radius: 8px
- Padding: 24px

**Source Cards:**
- Background: `#f9fafb`
- Border: 1px solid `#e5e7eb`
- Border radius: 6px
- Padding: 16px
- Hover: Border changes to `#d1d5db`

**Card Header:**
- Icon: 16x16px document icon
- Filename: 13px, 600 weight, `#111827`
- Horizontal flex layout

**Card Preview:**
- Font: 13px, 400 weight
- Color: `#6b7280`
- Line height: 1.6
- Truncated at 200 characters

---

### 6. Empty State
**Purpose:** Guide users when no results

**Specifications:**
- Centered layout
- Padding: 80px 32px
- Icon: 64x64px document icon, `#d1d5db`
- Title: 18px, 600 weight, `#111827`
- Description: 14px, `#6b7280`, max-width 480px

---

### 7. Error Message
**Purpose:** Display errors gracefully

**Specifications:**
- Background: `#fef2f2`
- Border: 1px solid `#fecaca`
- Border radius: 8px
- Padding: 12px 16px
- Color: `#991b1b`
- Icon: 16x16px alert icon

---

## Spacing System

**Base unit:** 4px

- **XXS:** 4px
- **XS:** 8px
- **SM:** 12px
- **MD:** 16px
- **LG:** 24px
- **XL:** 32px
- **XXL:** 48px

**Usage:**
- Component padding: 24px (LG)
- Section gaps: 24px (LG)
- Element gaps: 12px (SM)
- Inline gaps: 8px (XS)

---

## Interactive States

### Buttons
- **Default:** `#2563eb` background
- **Hover:** `#1d4ed8` background
- **Disabled:** `#9ca3af` background, no pointer

### Input Fields
- **Default:** `#d1d5db` border
- **Focus:** `#2563eb` border + `rgba(37, 99, 235, 0.1)` shadow
- **Disabled:** `#f9fafb` background

### Cards
- **Default:** `#e5e7eb` border
- **Hover:** `#d1d5db` border

### Sidebar Items
- **Default:** Transparent
- **Hover:** `#f3f4f6` background

---

## Icons

**Style:** Outline/stroke icons (not filled)
**Stroke width:** 1.5-2px
**Color:** Inherits from parent or `#9ca3af`

**Icon Set:**
- Search: Magnifying glass
- Document: Page with lines
- Clock: Clock face
- Alert: Circle with exclamation
- Logo: Grid/blocks pattern

---

## Responsive Breakpoints

### Desktop (> 1024px)
- Full layout with sidebar
- Max width: 1400px

### Tablet (640px - 1024px)
- Hide sidebar
- Full-width main content
- Maintain padding

### Mobile (< 640px)
- Stack search form vertically
- Reduce padding
- Smaller font sizes
- Full-width buttons

---

## Accessibility

### Contrast Ratios
- Body text: 7:1 (AAA)
- Secondary text: 4.5:1 (AA)
- Interactive elements: 4.5:1 (AA)

### Focus States
- Visible focus rings
- Blue outline with shadow
- Keyboard navigable

### Semantic HTML
- Proper heading hierarchy
- ARIA labels where needed
- Form labels associated

---

## Design Principles Applied

✅ **No gradients** - Flat colors only
✅ **No neon colors** - Professional blue accent
✅ **No playful elements** - Serious, corporate tone
✅ **Minimal decoration** - Function over form
✅ **High readability** - Generous spacing, clear hierarchy
✅ **Professional typography** - System fonts, proper sizing
✅ **Subtle interactions** - Smooth transitions, no animations
✅ **Executive-friendly** - Clean, trustworthy, authoritative

---

## Comparison to Consumer AI Tools

### What We DON'T Do (Consumer AI)
❌ Colorful gradients
❌ Playful animations
❌ Emoji overuse
❌ Rounded "bubble" messages
❌ Technical metrics visible
❌ "AI magic" branding

### What We DO (Enterprise)
✅ Clean white surfaces
✅ Subtle blue accents
✅ Professional typography
✅ Structured information
✅ Document-style layout
✅ Business-appropriate tone

---

## Implementation Notes

### CSS Architecture
- No CSS frameworks (pure CSS)
- BEM-like naming convention
- Mobile-first responsive
- CSS variables for theming (future)

### Performance
- System fonts (no web fonts)
- Minimal CSS (~300 lines)
- No heavy animations
- Fast rendering

### Browser Support
- Modern browsers (Chrome, Firefox, Safari, Edge)
- CSS Grid and Flexbox
- No IE11 support needed

---

## Future Enhancements

### Phase 2 Features
- Dark mode toggle
- Customizable sidebar
- Document upload UI
- Advanced filters
- Export functionality
- Keyboard shortcuts

### Design System
- Component library
- Design tokens
- Figma components
- Style guide documentation

---

**Design Status:** ✅ Production Ready
**Last Updated:** January 2026
**Designer:** Enterprise UX Team
