import re

# UPDATE app.js
with open("app.js", "r", encoding="utf-8") as f:
    app_js = f.read()

# Remove initPropertyFilters function
app_js = re.sub(
    r"/\* ============================================\n\s+6\. PROPERTY FILTER SYSTEM[\s\S]*?console\.log\('\[RI\] Property filters initialized'\);\n}",
    "",
    app_js
)

# Remove the try/catch initialization line for it
app_js = re.sub(
    r"^\s*try\s*\{\s*initPropertyFilters\(\);\s*\}\s*catch[^\n]*\n",
    "",
    app_js,
    flags=re.MULTILINE
)

with open("app.js", "w", encoding="utf-8") as f:
    f.write(app_js)

# UPDATE index.html
with open("index.html", "r", encoding="utf-8") as f:
    idx = f.read()

# 1. Real Estate section
re_cards = """      <!--
        REAL ESTATE PHOTOS:
        Place photos in these folders next to index.html:
        photos/land/land-1.jpg  land-2.jpg  land-3.jpg
        photos/houses/house-1.jpg  house-2.jpg
        photos/commercial/commercial-1.jpg
        Photos load automatically. No other changes needed.
      -->
      <!-- Property cards grid -->
      <div class="property-grid" id="propertyGrid">
        <!-- Card 1 -->
        <div class="property-card scroll-reveal">
          <div class="property-img" style="height: 220px;">
            <span class="property-badge">LAND</span>
            <img src="photos/land/land-1.jpg" alt="Land" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=800&q=80'">
          </div>
          <div class="property-body">
            <a href="#" class="btn btn-whatsapp" id="contactWhatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
          </div>
        </div>

        <!-- Card 2 -->
        <div class="property-card scroll-reveal">
          <div class="property-img" style="height: 220px;">
            <span class="property-badge">LAND</span>
            <img src="photos/land/land-2.jpg" alt="Land" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1524813686514-a57563d77965?w=800&q=80'">
          </div>
          <div class="property-body">
            <a href="#" class="btn btn-whatsapp" id="contactWhatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
          </div>
        </div>

        <!-- Card 3 -->
        <div class="property-card scroll-reveal">
          <div class="property-img" style="height: 220px;">
            <span class="property-badge">HOUSE</span>
            <img src="photos/houses/house-1.jpg" alt="House" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=800&q=80'">
          </div>
          <div class="property-body">
            <a href="#" class="btn btn-whatsapp" id="contactWhatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
          </div>
        </div>

        <!-- Card 4 -->
        <div class="property-card scroll-reveal">
          <div class="property-img" style="height: 220px;">
            <span class="property-badge">HOUSE</span>
            <img src="photos/houses/house-2.jpg" alt="House" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800&q=80'">
          </div>
          <div class="property-body">
            <a href="#" class="btn btn-whatsapp" id="contactWhatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
          </div>
        </div>

        <!-- Card 5 -->
        <div class="property-card scroll-reveal">
          <div class="property-img" style="height: 220px;">
            <span class="property-badge">COMMERCIAL</span>
            <img src="photos/commercial/commercial-1.jpg" alt="Commercial" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=800&q=80'">
          </div>
          <div class="property-body">
            <a href="#" class="btn btn-whatsapp" id="contactWhatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
          </div>
        </div>

        <!-- Card 6 -->
        <div class="property-card scroll-reveal">
          <div class="property-img" style="height: 220px;">
            <span class="property-badge">LAND</span>
            <img src="photos/land/land-3.jpg" alt="Land" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800&q=80'">
          </div>
          <div class="property-body">
            <a href="#" class="btn btn-whatsapp" id="contactWhatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
          </div>
        </div>
      </div>"""

# Find borders
start_re = idx.find('      <!-- Property filter tabs -->')
end_re = idx.find('    </div>\n  </section>\n\n  <!-- ============================================')
if start_re != -1 and end_re != -1:
    old_re = idx[start_re:end_re]
    idx = idx.replace(old_re, re_cards + '\n')

# 2. Automotive section
auto_cards = """      <!--
        AUTOMOTIVE PHOTOS:
        photos/cars/sale/car-1.jpg through car-6.jpg
        photos/cars/rental/rental-1.jpg through rental-3.jpg
        photos/cars/mods/mod-1-before.jpg + mod-1-after.jpg
                         mod-2-before.jpg + mod-2-after.jpg
                         mod-3-before.jpg + mod-3-after.jpg
        Update car name text in each card to match 
        the actual vehicle shown in the photo.
      -->
      <!-- Tab panels -->
      <div class="auto-panels">
        <!-- Sales panel -->
        <div class="auto-panel active" id="panel-sales">
          <div class="auto-panel-grid">
            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0;">
                <img src="photos/cars/sale/car-1.jpg" alt="Car" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1503376712394-6b3d1b4021bb?w=800&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">Toyota Land Cruiser V8</h3>
                <a href="#" class="btn btn-whatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
              </div>
            </div>

            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0;">
                <img src="photos/cars/sale/car-2.jpg" alt="Car" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1494976388531-d1058494cdd8?w=800&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">Range Rover Sport</h3>
                <a href="#" class="btn btn-whatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
              </div>
            </div>

            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0;">
                <img src="photos/cars/sale/car-3.jpg" alt="Car" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1542282088-fe8426682b8f?w=800&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">Mercedes-Benz G-Wagon</h3>
                <a href="#" class="btn btn-whatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
              </div>
            </div>

            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0;">
                <img src="photos/cars/sale/car-4.jpg" alt="Car" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=800&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">Porsche Cayenne</h3>
                <a href="#" class="btn btn-whatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
              </div>
            </div>

            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0;">
                <img src="photos/cars/sale/car-5.jpg" alt="Car" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1580273916550-e323be2ae537?w=800&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">BMW X5 M</h3>
                <a href="#" class="btn btn-whatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
              </div>
            </div>

            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0;">
                <img src="photos/cars/sale/car-6.jpg" alt="Car" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1549399542-7e3f8511588f?w=800&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">Lexus LX 570</h3>
                <a href="#" class="btn btn-whatsapp" style="width: 100%; justify-content: center;">Inquire via WhatsApp →</a>
              </div>
            </div>
          </div>
        </div>

        <!-- Rental panel -->
        <div class="auto-panel" id="panel-rental">
          <div class="auto-panel-grid">
            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0;">
                <img src="photos/cars/rental/rental-1.jpg" alt="Car" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1549314421-2bb411cf2432?w=800&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <div style="font-family: var(--font-mono); font-size: 0.72rem; color: var(--gold); margin-bottom: 0.5rem; text-transform: uppercase;">Available for Hire</div>
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">Executive Prado TXL</h3>
                <a href="#" class="btn btn-whatsapp" style="width: 100%; justify-content: center;">Book via WhatsApp →</a>
              </div>
            </div>

            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0;">
                <img src="photos/cars/rental/rental-2.jpg" alt="Car" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1549399542-7e3f8511588f?w=800&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <div style="font-family: var(--font-mono); font-size: 0.72rem; color: var(--gold); margin-bottom: 0.5rem; text-transform: uppercase;">Available for Hire</div>
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">Event Cruiser Fleet</h3>
                <a href="#" class="btn btn-whatsapp" style="width: 100%; justify-content: center;">Book via WhatsApp →</a>
              </div>
            </div>

            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0;">
                <img src="photos/cars/rental/rental-3.jpg" alt="Car" style="height: 100%; width: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1542282088-fe8426682b8f?w=800&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <div style="font-family: var(--font-mono); font-size: 0.72rem; color: var(--gold); margin-bottom: 0.5rem; text-transform: uppercase;">Available for Hire</div>
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">VIP G-Class</h3>
                <a href="#" class="btn btn-whatsapp" style="width: 100%; justify-content: center;">Book via WhatsApp →</a>
              </div>
            </div>
          </div>
        </div>

        <!-- Modifications panel -->
        <div class="auto-panel" id="panel-mods">
          <div class="auto-panel-grid">
            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0; display: flex;">
                <img src="photos/cars/mods/mod-1-before.jpg" alt="Before" style="width: 50%; height: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1603584173870-7f23fdae1b7a?w=400&q=80'">
                <img src="photos/cars/mods/mod-1-after.jpg" alt="After" style="width: 50%; height: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1549399542-7e3f8511588f?w=400&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">Performance Upgrades</h3>
                <p style="margin: 0; padding: 0; font-size: 0.85rem; color: var(--muted); line-height: 1.6;">ECU tuning, exhaust systems, suspension upgrades, and turbo installations.</p>
              </div>
            </div>

            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0; display: flex;">
                <img src="photos/cars/mods/mod-2-before.jpg" alt="Before" style="width: 50%; height: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1603584173870-7f23fdae1b7a?w=400&q=80'">
                <img src="photos/cars/mods/mod-2-after.jpg" alt="After" style="width: 50%; height: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1549399542-7e3f8511588f?w=400&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">Body Kits & Wraps</h3>
                <p style="margin: 0; padding: 0; font-size: 0.85rem; color: var(--muted); line-height: 1.6;">Custom body kits, vinyl wraps, paint protection film, and ceramic coating.</p>
              </div>
            </div>

            <div class="auto-feature-card scroll-reveal" style="padding: 0; overflow: hidden;">
              <div class="auto-feature-visual" style="height: 210px; padding: 0; display: flex;">
                <img src="photos/cars/mods/mod-3-before.jpg" alt="Before" style="width: 50%; height: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1603584173870-7f23fdae1b7a?w=400&q=80'">
                <img src="photos/cars/mods/mod-3-after.jpg" alt="After" style="width: 50%; height: 100%; object-fit: cover;" onerror="this.src='https://images.unsplash.com/photo-1549399542-7e3f8511588f?w=400&q=80'">
              </div>
              <div class="auto-body" style="padding: 1.25rem 1.5rem;">
                <h3 style="font-family: var(--font-display); font-size: 1.1rem; color: var(--white); margin: 0 0 1rem 0; padding: 0;">Interior & Audio</h3>
                <p style="margin: 0; padding: 0; font-size: 0.85rem; color: var(--muted); line-height: 1.6;">Custom leather upholstery, premium sound system installation, ambient lighting.</p>
              </div>
            </div>
          </div>
        </div>
      </div>"""

start_auto = idx.find('      <!-- Tab panels -->')
end_auto = idx.find('    </div>\n    <div class="section-line"></div>\n  </section>\n\n  <!-- ============================================')
if start_auto != -1 and end_auto != -1:
    old_auto = idx[start_auto:end_auto]
    idx = idx.replace(old_auto, auto_cards + '\n')

with open("index.html", "w", encoding="utf-8") as f:
    f.write(idx)

print("success")
