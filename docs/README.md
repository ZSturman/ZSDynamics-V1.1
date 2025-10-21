# ZSDynamics Static Portfolio

This is a static version of the ZSDynamics portfolio website.

## Running the Site

To serve this site locally:

```bash
npx serve docs
```

Or if you have serve installed globally:

```bash
serve docs
```

Then open your browser to the URL shown in the terminal (usually http://localhost:3000).

## Structure

- `index.html` - Home page
- `/about/` - About page
- `/portfolio/` - Portfolio page  
- `/data_analytics/` - Data Analytics page
- `/back_end/` - Back-end Developer page
- `/front_end/` - Front-end Developer page
- `/contact/` - Contact page
- `/sliding_scale_project_page/` - Sliding Scale Project page
- `/battle_fictional_character/` - Character Battle page
- `/periodic_table/` - Periodic Table page
- `/static/` - Static assets (CSS, JS, images)
- `/dashboard_data/` - Data files for dashboard
- `/dash_app/` - Dash application (if available)

## Note

This static version removes server-side functionality like:
- Email sending
- Form submissions  
- Database interactions
- Session management

The contact forms and subscription forms are preserved for styling but will not function.
