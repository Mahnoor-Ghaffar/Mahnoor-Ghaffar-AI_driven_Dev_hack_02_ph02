---
name: frontend-skill
description: Build user interfaces by creating pages, reusable components, layouts, and applying modern styling techniques.
---

# Frontend Development Skill

## Instructions

1. **Page Structure**
   - Create application pages (Home, About, Dashboard, etc.)
   - Organize pages using routing
   - Maintain consistent layout across pages
   - Optimize for performance and accessibility

2. **Component Development**
   - Build reusable UI components
   - Use props and state effectively
   - Follow component-based architecture
   - Keep components small and focused

3. **Layout & Styling**
   - Implement responsive layouts (Flexbox, Grid)
   - Apply consistent spacing and typography
   - Use modern CSS frameworks or utility classes
   - Ensure cross-browser compatibility

## Best Practices
- Use semantic HTML elements
- Follow mobile-first design
- Keep components reusable and scalable
- Maintain a consistent design system
- Avoid inline styles for large projects
- Optimize assets for faster loading

## Example Structure

```jsx
// Layout.jsx
export default function Layout({ children }) {
  return (
    <main className="container">
      <header className="header">Header</header>
      <section className="content">{children}</section>
      <footer className="footer">Footer</footer>
    </main>
  );
}
