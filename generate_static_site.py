#!/usr/bin/env python3
"""
Static Site Generator for ZSDynamics Portfolio
Converts the Flask application to static HTML files in /docs directory
"""

import os
import shutil
import sys
import json
import re
from pathlib import Path
from portfolio import app


class StaticSiteGenerator:
    def __init__(self, output_dir="docs"):
        self.output_dir = Path(output_dir)
        
        # Routes to generate static pages for
        self.routes = [
            "/",
            "/home", 
            "/about",
            "/portfolio",
            "/data_analytics",
            "/back_end",
            "/front_end",
            "/contact",
            "/sliding_scale_project_page",
            "/battle_fictional_character",
            "/periodic_table"
        ]
        
    def setup_output_directory(self):
        """Create and clean the output directory"""
        if self.output_dir.exists():
            shutil.rmtree(self.output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        print(f"Created output directory: {self.output_dir}")
        
    def fetch_and_save_page(self, route):
        """Generate a page directly from Flask app and save as static HTML"""
        try:
            # Use Flask's test client to get the response without starting a server
            with app.test_client() as client:
                response = client.get(route)
                
                if response.status_code != 200:
                    print(f"Error: {route} returned status {response.status_code}")
                    return False
            
                # Get the HTML content
                html_content = response.get_data(as_text=True)
                
                # Process the HTML content to make it work for static serving
                html_content = self.process_html_content(html_content, route)
            
            # Determine output file path
            if route in ["/", "/home"]:
                output_file = self.output_dir / "index.html"
            else:
                # Remove leading slash and create directory structure
                clean_route = route.lstrip("/")
                if clean_route:
                    output_file = self.output_dir / clean_route / "index.html"
                else:
                    output_file = self.output_dir / "index.html"
                    
            # Create directory if needed
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            # Write the processed HTML
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(html_content)
                
            print(f"Generated: {output_file}")
            return True
            
        except Exception as e:
            print(f"Error generating {route}: {e}")
            return False
            
    def process_html_content(self, html_content, current_route):
        """Process HTML content to work with static files"""
        
        # Convert Flask url_for() links to relative paths
        # This regex finds url_for patterns and converts them
        def replace_url_for(match):
            endpoint = match.group(1).strip("'\"")
            
            # Map Flask endpoints to static paths
            endpoint_map = {
                'home': '/',
                'about': '/about/',
                'portfolio': '/portfolio/',
                'data_analytics': '/data_analytics/',
                'back_end': '/back_end/',
                'front_end': '/front_end/',
                'front_end': '/front_end/',
                'contact': '/contact/',
                'sliding_scale_project_page': '/sliding_scale_project_page/',
                'battle_fictional_character': '/battle_fictional_character/',
                'periodic_table': '/periodic_table/',
                'static': '/static/'
            }
            
            if endpoint == 'static':
                # Handle static files
                filename = match.group(2) if len(match.groups()) > 1 else ''
                return f"/static/{filename}"
            
            return endpoint_map.get(endpoint, f"/{endpoint}/")
            
        # Replace url_for patterns
        html_content = re.sub(
            r"url_for\(['\"]([^'\"]+)['\"](?:,\s*filename=['\"]([^'\"]+)['\"])?\)",
            replace_url_for,
            html_content
        )
        
        # Handle Flask static URLs
        html_content = re.sub(
            r'/static/',
            './static/' if current_route != '/' else 'static/',
            html_content
        )
        
        # Remove Flask-specific form handling (make forms non-functional but keep styling)
        html_content = re.sub(
            r'action=["\'][^"\']*["\']',
            'action="#"',
            html_content
        )
        
        # Remove Flask flash messages and sessions (they won't work in static mode)
        html_content = re.sub(
            r'{%\s*with\s+messages\s*=\s*get_flashed_messages.*?%}.*?{%\s*endwith\s*%}',
            '',
            html_content,
            flags=re.DOTALL
        )
        
        return html_content
        
    def copy_static_assets(self):
        """Copy all static files to the output directory"""
        static_source = Path("portfolio/static")
        static_dest = self.output_dir / "static"
        
        if static_source.exists():
            shutil.copytree(static_source, static_dest, dirs_exist_ok=True)
            print(f"Copied static assets to {static_dest}")
            
        # Also copy dashboard data if needed
        dashboard_data_source = Path("portfolio/dashboard_data")
        dashboard_data_dest = self.output_dir / "dashboard_data"
        
        if dashboard_data_source.exists():
            shutil.copytree(dashboard_data_source, dashboard_data_dest, dirs_exist_ok=True)
            print(f"Copied dashboard data to {dashboard_data_dest}")
            
        # Copy Dash application data
        dash_data_source = Path("portfolio/dash_application/data")
        dash_data_dest = self.output_dir / "dash_application" / "data"
        
        if dash_data_source.exists():
            shutil.copytree(dash_data_source, dash_data_dest, dirs_exist_ok=True)
            print(f"Copied Dash data to {dash_data_dest}")
            
    def generate_dash_static_content(self):
        """Generate static content for Dash application"""
        try:
            # Try to generate Dash content using Flask test client
            with app.test_client() as client:
                response = client.get("/dash_app/")
                
                if response.status_code == 200:
                    # Create dash_app directory
                    dash_dir = self.output_dir / "dash_app"
                    dash_dir.mkdir(parents=True, exist_ok=True)
                    
                    # Save the Dash app HTML
                    html_content = response.get_data(as_text=True)
                    dash_html = self.process_html_content(html_content, "/dash_app/")
                    with open(dash_dir / "index.html", 'w', encoding='utf-8') as f:
                        f.write(dash_html)
                        
                    print(f"Generated Dash app static content")
                    return True
                
        except Exception as e:
            print(f"Warning: Could not generate Dash static content: {e}")
            
        return False
        
    def create_package_json(self):
        """Create package.json for npx serve compatibility"""
        package_json = {
            "name": "zsdynamics-static",
            "version": "1.0.0",
            "description": "Static version of ZSDynamics portfolio",
            "scripts": {
                "serve": "serve .",
                "start": "serve ."
            },
            "devDependencies": {
                "serve": "^14.0.0"
            }
        }
        
        with open(self.output_dir / "package.json", 'w') as f:
            json.dump(package_json, f, indent=2)
            
        print("Created package.json")
        
    def create_serve_config(self):
        """Create serve.json for proper routing"""
        serve_config = {
            "public": ".",
            "rewrites": [
                { "source": "/about/**", "destination": "/about/index.html" },
                { "source": "/portfolio/**", "destination": "/portfolio/index.html" },
                { "source": "/data_analytics/**", "destination": "/data_analytics/index.html" },
                { "source": "/back_end/**", "destination": "/back_end/index.html" },
                { "source": "/front_end/**", "destination": "/front_end/index.html" },
                { "source": "/contact/**", "destination": "/contact/index.html" },
                { "source": "/sliding_scale_project_page/**", "destination": "/sliding_scale_project_page/index.html" },
                { "source": "/battle_fictional_character/**", "destination": "/battle_fictional_character/index.html" },
                { "source": "/periodic_table/**", "destination": "/periodic_table/index.html" },
                { "source": "/dash_app/**", "destination": "/dash_app/index.html" }
            ]
        }
        
        with open(self.output_dir / "serve.json", 'w') as f:
            json.dump(serve_config, f, indent=2)
            
        print("Created serve.json")
        
    def create_readme(self):
        """Create README for the static site"""
        readme_content = """# ZSDynamics Static Portfolio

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
"""
        
        with open(self.output_dir / "README.md", 'w') as f:
            f.write(readme_content)
            
        print("Created README.md")
        
    def generate(self):
        """Main method to generate the static site"""
        print("Starting static site generation...")
        
        # Setup
        self.setup_output_directory()
            
        try:
            # Generate static pages using Flask test client
            success_count = 0
            for route in self.routes:
                if self.fetch_and_save_page(route):
                    success_count += 1
                    
            print(f"Generated {success_count}/{len(self.routes)} pages successfully")
            
            # Copy static assets
            self.copy_static_assets()
            
            # Try to generate Dash content
            self.generate_dash_static_content()
            
            # Create configuration files
            self.create_package_json()
            self.create_serve_config()
            self.create_readme()
            
            print(f"\n✅ Static site generation complete!")
            print(f"📁 Output directory: {self.output_dir.absolute()}")
            print(f"🚀 To serve: npx serve {self.output_dir}")
            
            return True
            
        except Exception as e:
            print(f"Error during generation: {e}")
            return False


if __name__ == "__main__":
    generator = StaticSiteGenerator()
    success = generator.generate()
    sys.exit(0 if success else 1)