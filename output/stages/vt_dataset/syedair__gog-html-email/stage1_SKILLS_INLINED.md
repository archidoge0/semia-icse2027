---
name: gog-html-email
description: Send beautifully formatted HTML emails via gog CLI with templates and styling
homepage: https://gogcli.sh
metadata:
  {
    "openclaw":
      {
        "emoji": "📧",
        "requires": { "bins": ["gog"] }
      }
  }
---

# gog-html-email

Enhanced HTML email formatting for gog CLI with ready-to-use templates.

## How to Send HTML Emails

**ALWAYS use this exact workflow:**

1. Read the appropriate template file from `workspace/skills/gog-html-email/templates/`
2. Replace placeholders using `sed` commands
3. Send via `gog gmail send --body-html`

**Example:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/basic.html)
HTML=$(echo "$TEMPLATE" | sed 's/\[NAME\]/John/g' | sed 's/\[MESSAGE\]/Your message here/g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

**For multi-paragraph messages:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/basic.html)
# Replace [MESSAGE] with multiple <p> tags for proper spacing
MESSAGE='<p style="margin: 0 0 16px 0;">First paragraph.</p><p style="margin: 0 0 16px 0;">Second paragraph.</p><p style="margin: 0 0 16px 0;">Third paragraph.</p>'
HTML=$(echo "$TEMPLATE" | sed "s|\[MESSAGE\]|$MESSAGE|g" | sed 's/\[NAME\]/John/g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

**DO NOT:**
- Manually construct HTML strings
- Use heredocs or multi-line strings
- Include literal `\n` characters in HTML
- Put multiple paragraphs in a single `<p>` tag

## Template Selection Guide

Choose the right template based on the email purpose:

**Business/Professional:**
- `basic.html` - Simple professional emails
- `meeting.html` - Meeting invitations (requires: NAME, TOPIC, DATE, TIME, DURATION, LOCATION, SIGNATURE)
- `follow-up.html` - Follow-up emails
- `status-update.html` - Project updates
- `invoice.html` - Invoices and payments
- `button.html` - Emails with call-to-action buttons
- `newsletter.html` - Newsletters

**Islamic/Religious:**
- `jummah.html` - Friday greetings (Jummah Mubarak)
- `eid.html` - Eid celebrations (Eid Mubarak)
- `ramadan.html` - Ramadan greetings (Ramadan Mubarak)

**Celebrations:**
- `birthday.html` - Birthday wishes
- `anniversary.html` - Anniversary wishes
- `congratulations.html` - Congratulations messages
- `new-year.html` - New Year wishes (requires: NAME, MESSAGE, YEAR, SIGNATURE)

**Other:**
- `welcome.html` - Welcome new users
- `thank-you.html` - Thank you messages
- `highlight.html` - Important announcements
- `multi-paragraph.html` - Long-form content

## HTML Template Files

All templates are available in the `templates/` directory. Each template uses placeholder variables in `[BRACKETS]` that you can replace with actual content.

### Available Templates

1. **basic.html** - Simple professional email
   - Placeholders: `[NAME]`, `[MESSAGE]`, `[SIGNATURE]`

2. **highlight.html** - Email with highlighted box
   - Placeholders: `[NAME]`, `[HIGHLIGHT_MESSAGE]`, `[MESSAGE]`, `[SIGNATURE]`

3. **button.html** - Email with call-to-action button
   - Placeholders: `[NAME]`, `[MESSAGE]`, `[BUTTON_URL]`, `[BUTTON_TEXT]`, `[SIGNATURE]`

4. **multi-paragraph.html** - Multiple paragraph email
   - Placeholders: `[NAME]`, `[PARAGRAPH_1]`, `[PARAGRAPH_2]`, `[PARAGRAPH_3]`, `[SIGNATURE]`

5. **meeting.html** - Meeting invitation
   - Placeholders: `[NAME]`, `[TOPIC]`, `[DATE]`, `[TIME]`, `[DURATION]`, `[LOCATION]`, `[SIGNATURE]`

6. **follow-up.html** - Follow-up email
   - Placeholders: `[NAME]`, `[TOPIC]`, `[MESSAGE]`, `[SIGNATURE]`

7. **newsletter.html** - Newsletter format
   - Placeholders: `[NEWSLETTER_TITLE]`, `[DATE]`, `[SECTION_1_TITLE]`, `[SECTION_1_CONTENT]`, `[SECTION_2_TITLE]`, `[SECTION_2_CONTENT]`

8. **invoice.html** - Invoice notification
   - Placeholders: `[NAME]`, `[INVOICE_NUMBER]`, `[DATE]`, `[AMOUNT]`, `[DUE_DATE]`, `[DESCRIPTION]`, `[PAYMENT_URL]`, `[SIGNATURE]`

9. **welcome.html** - Welcome email with CTA
   - Placeholders: `[NAME]`, `[MESSAGE]`, `[GET_STARTED_URL]`, `[SIGNATURE]`

10. **status-update.html** - Project status update
    - Placeholders: `[NAME]`, `[PROJECT_NAME]`, `[COMPLETED_ITEMS]`, `[IN_PROGRESS_ITEMS]`, `[BLOCKED_ITEMS]`, `[NEXT_STEPS]`, `[SIGNATURE]`

### Special Occasion Templates

11. **jummah.html** - Jummah Mubarak greeting
    - Placeholders: `[NAME]`, `[MESSAGE]`, `[SIGNATURE]`
    - Features: Islamic greeting with blue gradient background

12. **eid.html** - Eid Mubarak greeting
    - Placeholders: `[NAME]`, `[MESSAGE]`, `[SIGNATURE]`
    - Features: Green gradient background with Islamic blessings

13. **ramadan.html** - Ramadan Mubarak greeting
    - Placeholders: `[NAME]`, `[MESSAGE]`, `[SIGNATURE]`
    - Features: Purple gradient background with Ramadan wishes

14. **birthday.html** - Birthday wishes
    - Placeholders: `[NAME]`, `[MESSAGE]`, `[SIGNATURE]`
    - Features: Pink gradient background with celebration emojis

15. **anniversary.html** - Anniversary wishes
    - Placeholders: `[NAME]`, `[MESSAGE]`, `[SIGNATURE]`
    - Features: Pink-yellow gradient with romantic theme

16. **congratulations.html** - Congratulations message
    - Placeholders: `[NAME]`, `[MESSAGE]`, `[SIGNATURE]`
    - Features: Gold-blue gradient with success theme

17. **thank-you.html** - Thank you message
    - Placeholders: `[NAME]`, `[MESSAGE]`, `[SIGNATURE]`
    - Features: Soft pastel gradient with gratitude theme

18. **new-year.html** - New Year wishes
    - Placeholders: `[NAME]`, `[MESSAGE]`, `[YEAR]`, `[SIGNATURE]`
    - Features: Purple gradient with celebration theme

### Using Templates Directly

```bash
# Read template, replace placeholders, and send
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/basic.html)
HTML=$(echo "$TEMPLATE" | sed 's/\[NAME\]/John/g' | sed 's/\[MESSAGE\]/Your message here/g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

### Quick Examples

**Basic email:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/basic.html)
HTML=$(echo "$TEMPLATE" | sed 's/\[NAME\]/John/g' | sed 's/\[MESSAGE\]/Just wanted to check in on the project status./g' | sed 's/\[SIGNATURE\]/Sarah/g')
gog gmail send --to john@example.com --subject "Project Check-in" --body-html "$HTML"
```

**Meeting invitation:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/meeting.html)
HTML=$(echo "$TEMPLATE" | sed 's/\[NAME\]/Team/g' | sed 's/\[TOPIC\]/Q1 Planning/g' | sed 's/\[DATE\]/March 15, 2026/g' | sed 's/\[TIME\]/2:00 PM/g' | sed 's/\[DURATION\]/1 hour/g' | sed 's/\[LOCATION\]/Conference Room A/g' | sed 's/\[SIGNATURE\]/Alex/g')
gog gmail send --to team@example.com --subject "Q1 Planning Meeting" --body-html "$HTML"
```

**Email with button:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/button.html)
HTML=$(echo "$TEMPLATE" | sed 's/\[NAME\]/Sarah/g' | sed 's/\[MESSAGE\]/Please review the latest document./g' | sed 's|\[BUTTON_URL\]|https://docs.example.com/report|g' | sed 's/\[BUTTON_TEXT\]/View Document/g' | sed 's/\[SIGNATURE\]/Mike/g')
gog gmail send --to sarah@example.com --subject "Document Review" --body-html "$HTML"
```

**Jummah Mubarak:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/jummah.html)
HTML=$(echo "$TEMPLATE" | sed 's/\[NAME\]/Ahmed/g' | sed 's/\[MESSAGE\]/Wishing you a blessed Friday filled with peace and blessings./g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to ahmed@example.com --subject "Jummah Mubarak" --body-html "$HTML"
```

**Eid Mubarak:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/eid.html)
HTML=$(echo "$TEMPLATE" | sed 's/\[NAME\]/Family/g' | sed 's/\[MESSAGE\]/May this Eid bring joy, happiness, and prosperity to you and your loved ones./g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to family@example.com --subject "Eid Mubarak" --body-html "$HTML"
```

**Birthday wishes:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/birthday.html)
HTML=$(echo "$TEMPLATE" | sed 's/\[NAME\]/Sarah/g' | sed 's/\[MESSAGE\]/Hope your special day is filled with joy, laughter, and wonderful memories!/g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to sarah@example.com --subject "Happy Birthday!" --body-html "$HTML"
```

## Best Practices

1. **Use template files** - All templates are pre-formatted and tested
2. **Single-line HTML** - Templates are already single-line to avoid formatting issues
3. **Inline CSS** - All templates use inline styles for email client compatibility
4. **Max Width** - Templates are set to 600px for optimal viewing
5. **System Fonts** - Templates use `-apple-system, BlinkMacSystemFont, Segoe UI, Roboto` for best rendering
6. **Test First** - Send to yourself before sending to recipients
7. **Replace all placeholders** - Make sure to replace all `[PLACEHOLDER]` values with actual content

## Customizing Templates

You can customize template colors, fonts, and styling by adding additional `sed` commands to replace CSS values.

### Common Customizations

**Change gradient colors:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/birthday.html)
# Replace pink gradient with blue gradient
HTML=$(echo "$TEMPLATE" | sed 's/#f093fb/#4facfe/g' | sed 's/#f5576c/#00f2fe/g')
# Then replace placeholders and send
HTML=$(echo "$HTML" | sed 's/\[NAME\]/John/g' | sed 's/\[MESSAGE\]/Your message/g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

**Change primary color:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/basic.html)
# Change all blue (#007bff) to purple (#667eea)
HTML=$(echo "$TEMPLATE" | sed 's/#007bff/#667eea/g')
HTML=$(echo "$HTML" | sed 's/\[NAME\]/John/g' | sed 's/\[MESSAGE\]/Your message/g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

**Change background color:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/highlight.html)
# Change highlight box from light gray to light blue
HTML=$(echo "$TEMPLATE" | sed 's/#f8f9fa/#e3f2fd/g')
HTML=$(echo "$HTML" | sed 's/\[NAME\]/John/g' | sed 's/\[MESSAGE\]/Your message/g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

**Change font size:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/basic.html)
# Make heading larger (36px to 48px)
HTML=$(echo "$TEMPLATE" | sed 's/font-size: 36px/font-size: 48px/g')
HTML=$(echo "$HTML" | sed 's/\[NAME\]/John/g' | sed 's/\[MESSAGE\]/Your message/g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

**Change layout alignment (left-align instead of center):**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/basic.html)
# Remove centering: change "margin: 0 auto" to "margin: 0"
HTML=$(echo "$TEMPLATE" | sed 's/margin: 0 auto/margin: 0/g')
HTML=$(echo "$HTML" | sed 's/\[NAME\]/John/g' | sed 's/\[MESSAGE\]/Your message/g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

### Color Palette Reference

**Current template colors:**

**Birthday (Pink):**
- Gradient: `#f093fb` → `#f5576c`
- Heading: `#f5576c`

**Eid (Green):**
- Gradient: `#11998e` → `#38ef7d`
- Heading: `#11998e`

**Jummah (Blue):**
- Gradient: `#4facfe` → `#00f2fe`
- Heading: `#4facfe`

**Ramadan (Purple):**
- Gradient: `#667eea` → `#764ba2`
- Heading: `#667eea`

**Anniversary (Pink-Yellow):**
- Gradient: `#fa709a` → `#fee140`
- Heading: `#fa709a`

**Congratulations (Gold-Blue):**
- Gradient: `#ffd89b` → `#19547b`
- Heading: `#19547b`

**Thank You (Pastel):**
- Gradient: `#a8edea` → `#fed6e3`

**New Year (Purple):**
- Gradient: `#667eea` → `#764ba2`
- Heading: `#667eea`

**Suggested alternative palettes:**
- Ocean: `#2E3192` → `#1BFFFF`
- Sunset: `#FF512F` → `#F09819`
- Forest: `#134E5E` → `#71B280`
- Royal: `#8E2DE2` → `#4A00E0`
- Warm: `#FF6B6B` → `#FFE66D`
- Cool: `#4ECDC4` → `#556270`

### Advanced Customization

**Multiple color changes:**
```bash
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/birthday.html)
# Change to ocean theme
HTML=$(echo "$TEMPLATE" | \
  sed 's/#f093fb/#2E3192/g' | \
  sed 's/#f5576c/#1BFFFF/g' | \
  sed 's/\[NAME\]/John/g' | \
  sed 's/\[MESSAGE\]/Your message/g' | \
  sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

**Create custom template variant:**
```bash
# Save customized version as new template
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/birthday.html)
echo "$TEMPLATE" | sed 's/#f093fb/#2E3192/g' | sed 's/#f5576c/#1BFFFF/g' > workspace/skills/gog-html-email/templates/birthday-ocean.html
# Now use the custom template
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/birthday-ocean.html)
HTML=$(echo "$TEMPLATE" | sed 's/\[NAME\]/John/g' | sed 's/\[MESSAGE\]/Your message/g' | sed 's/\[SIGNATURE\]/Your Name/g')
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

## Notes

- Templates are single-line HTML to prevent formatting issues
- For complex layouts (tables, multiple sections), create a custom template file
- Always test HTML emails in multiple clients (Gmail, Outlook, Apple Mail)
- Use plain text (`--body`) for simple messages without formatting needs

## [Additional Markdown]

### templates/README.md

# HTML Email Templates

This directory contains pre-built HTML email templates that can be used with the gog CLI.

## Template Files

All templates are single-line HTML (no newlines) to prevent formatting issues when used with bash commands. Each template uses placeholder variables in `[BRACKETS]` that you replace with actual content.

### Template List

**Business & Professional:**
- **basic.html** - Simple professional email
- **highlight.html** - Email with highlighted information box
- **button.html** - Email with call-to-action button
- **multi-paragraph.html** - Multiple paragraph email
- **meeting.html** - Meeting invitation with details box
- **follow-up.html** - Follow-up email template
- **newsletter.html** - Newsletter format with sections
- **invoice.html** - Invoice notification with payment button
- **welcome.html** - Welcome email with CTA button
- **status-update.html** - Project status with color-coded sections

**Special Occasions:**
- **jummah.html** - Jummah Mubarak greeting (blue gradient, Islamic theme)
- **eid.html** - Eid Mubarak greeting (green gradient, Islamic blessings)
- **ramadan.html** - Ramadan Mubarak greeting (purple gradient, blessed month)
- **birthday.html** - Birthday wishes (pink gradient, celebration theme)
- **anniversary.html** - Anniversary wishes (pink-yellow gradient, romantic)
- **congratulations.html** - Congratulations message (gold-blue gradient, success)
- **thank-you.html** - Thank you message (pastel gradient, gratitude)
- **new-year.html** - New Year wishes (purple gradient, celebration)

## Usage Pattern

```bash
# 1. Read the template file
TEMPLATE=$(cat workspace/skills/gog-html-email/templates/TEMPLATE_NAME.html)

# 2. Replace placeholders using sed
HTML=$(echo "$TEMPLATE" | sed 's/\[PLACEHOLDER1\]/value1/g' | sed 's/\[PLACEHOLDER2\]/value2/g')

# 3. Send via gog
gog gmail send --to recipient@example.com --subject "Subject" --body-html "$HTML"
```

## Important Notes

- All templates use inline CSS for maximum email client compatibility
- Templates are single-line to avoid bash heredoc issues
- Always use `<p>` tags or `<br>` for line breaks, never literal `\n` characters
- Max width is 600px for optimal viewing across devices
- System fonts are used for best cross-platform rendering

## Customization

You can create your own templates by:
1. Copying an existing template
2. Modifying the HTML structure and styling
3. Using `[PLACEHOLDER]` syntax for dynamic content
4. Keeping everything on a single line (no newlines in the HTML)

## Testing

Always test your emails before sending to recipients:

```bash
# Send test to yourself
gog gmail send --to your-email@example.com --subject "Test" --body-html "$HTML"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "syedair",
  "slug": "gog-html-email",
  "displayName": "Gog Html Email",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771221951956,
    "commit": "https://github.com/openclaw/skills/commit/025caed5e96d6da308042adf45c77ea77eebd7b2"
  },
  "history": []
}
```

### templates/anniversary.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px; background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);"><div style="background-color: #ffffff; border-radius: 12px; padding: 32px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);"><div style="text-align: center; margin-bottom: 24px;"><h1 style="margin: 0 0 8px 0; font-size: 36px; color: #fa709a;">💕 Happy Anniversary 💕</h1><p style="margin: 0; font-size: 18px; color: #fee140; font-weight: 600; text-shadow: 1px 1px 2px rgba(0,0,0,0.1);">Celebrating your special day</p></div><p style="margin: 0 0 16px 0;">Dear [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><div style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); color: #ffffff; padding: 24px; margin: 24px 0; border-radius: 8px; text-align: center;"><p style="margin: 0 0 12px 0; font-size: 24px;">🌹 ❤️ 🥂</p><p style="margin: 0; font-size: 16px; font-weight: 500; text-shadow: 1px 1px 2px rgba(0,0,0,0.2);">Wishing you many more years of love, laughter, and happiness together!</p></div><p style="margin: 0 0 16px 0;">With love and best wishes,<br>[SIGNATURE]</p></div></body></html>
```

### templates/basic.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;"><p style="margin: 0 0 16px 0;">Hi [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><p style="margin: 0 0 16px 0;">Best regards,<br>[SIGNATURE]</p></body></html>
```

### templates/birthday.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px; background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);"><div style="background-color: #ffffff; border-radius: 12px; padding: 32px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);"><div style="text-align: center; margin-bottom: 24px;"><h1 style="margin: 0 0 8px 0; font-size: 42px; color: #f5576c;">🎉 Happy Birthday! 🎂</h1><p style="margin: 0; font-size: 20px; color: #f093fb; font-weight: 600;">Wishing you an amazing day!</p></div><p style="margin: 0 0 16px 0;">Dear [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: #ffffff; padding: 24px; margin: 24px 0; border-radius: 8px; text-align: center;"><p style="margin: 0 0 12px 0; font-size: 24px;">🎈 🎁 🎊</p><p style="margin: 0; font-size: 16px; font-weight: 500;">May this year bring you joy, success, and wonderful memories!</p></div><p style="margin: 0 0 16px 0;">Warmest wishes,<br>[SIGNATURE]</p></div></body></html>
```

### templates/button.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;"><p style="margin: 0 0 16px 0;">Hi [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><div style="text-align: center; margin: 24px 0;"><a href="[BUTTON_URL]" style="display: inline-block; background-color: #007bff; color: #ffffff; text-decoration: none; padding: 12px 24px; border-radius: 6px; font-weight: 500;">[BUTTON_TEXT]</a></div><p style="margin: 0 0 16px 0;">Best regards,<br>[SIGNATURE]</p></body></html>
```

### templates/congratulations.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px; background: linear-gradient(135deg, #ffd89b 0%, #19547b 100%);"><div style="background-color: #ffffff; border-radius: 12px; padding: 32px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);"><div style="text-align: center; margin-bottom: 24px;"><h1 style="margin: 0 0 8px 0; font-size: 42px; color: #19547b;">🎊 Congratulations! 🎉</h1><p style="margin: 0; font-size: 20px; color: #ffd89b; font-weight: 600; text-shadow: 1px 1px 2px rgba(0,0,0,0.1);">Well deserved success!</p></div><p style="margin: 0 0 16px 0;">Dear [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><div style="background: linear-gradient(135deg, #ffd89b 0%, #19547b 100%); color: #ffffff; padding: 24px; margin: 24px 0; border-radius: 8px; text-align: center;"><p style="margin: 0 0 12px 0; font-size: 24px;">🏆 ⭐ 🎯</p><p style="margin: 0; font-size: 16px; font-weight: 500;">Your hard work and dedication have paid off. Wishing you continued success!</p></div><p style="margin: 0 0 16px 0;">Best wishes,<br>[SIGNATURE]</p></div></body></html>
```

### templates/eid.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px; background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);"><div style="background-color: #ffffff; border-radius: 12px; padding: 32px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);"><div style="text-align: center; margin-bottom: 24px;"><h1 style="margin: 0 0 8px 0; font-size: 36px; color: #11998e;">🌙✨ Eid Mubarak</h1><p style="margin: 0; font-size: 18px; color: #38ef7d; font-weight: 600;">Taqabbal Allahu minna wa minkum</p></div><p style="margin: 0 0 16px 0;">Dear [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><div style="background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); color: #ffffff; padding: 20px; margin: 24px 0; border-radius: 8px; text-align: center;"><p style="margin: 0 0 8px 0; font-size: 18px; font-weight: 600;">May Allah bless you with happiness, success, and prosperity.</p><p style="margin: 0; font-size: 14px; font-style: italic;">Eid Mubarak to you and your loved ones!</p></div><p style="margin: 0 0 16px 0;">With warm wishes,<br>[SIGNATURE]</p></div></body></html>
```

### templates/follow-up.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;"><p style="margin: 0 0 16px 0;">Hi [NAME],</p><p style="margin: 0 0 16px 0;">I wanted to follow up on [TOPIC] from our previous conversation.</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><p style="margin: 0 0 16px 0;">Looking forward to your response.</p><p style="margin: 0 0 16px 0;">Best regards,<br>[SIGNATURE]</p></body></html>
```

### templates/highlight.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;"><p style="margin: 0 0 16px 0;">Hi [NAME],</p><div style="background-color: #f8f9fa; border-left: 4px solid #007bff; padding: 16px; margin: 0 0 16px 0; border-radius: 4px;"><p style="margin: 0; font-weight: 500;">[HIGHLIGHT_MESSAGE]</p></div><p style="margin: 0 0 16px 0;">[MESSAGE]</p><p style="margin: 0 0 16px 0;">Best regards,<br>[SIGNATURE]</p></body></html>
```

### templates/invoice.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;"><p style="margin: 0 0 16px 0;">Hi [NAME],</p><p style="margin: 0 0 16px 0;">Please find your invoice details below:</p><div style="background-color: #f8f9fa; padding: 16px; margin: 16px 0; border-radius: 4px;"><p style="margin: 0 0 8px 0; font-weight: 600;">Invoice #[INVOICE_NUMBER]</p><p style="margin: 0 0 4px 0;"><strong>Date:</strong> [DATE]</p><p style="margin: 0 0 4px 0;"><strong>Amount:</strong> [AMOUNT]</p><p style="margin: 0 0 4px 0;"><strong>Due Date:</strong> [DUE_DATE]</p><p style="margin: 0;"><strong>Description:</strong> [DESCRIPTION]</p></div><div style="text-align: center; margin: 24px 0;"><a href="[PAYMENT_URL]" style="display: inline-block; background-color: #28a745; color: #ffffff; text-decoration: none; padding: 12px 24px; border-radius: 6px; font-weight: 500;">Pay Now</a></div><p style="margin: 0 0 16px 0;">Thank you for your business!</p><p style="margin: 0 0 16px 0;">Best regards,<br>[SIGNATURE]</p></body></html>
```

### templates/jummah.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px; background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);"><div style="background-color: #ffffff; border-radius: 12px; padding: 32px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);"><div style="text-align: center; margin-bottom: 24px;"><h1 style="margin: 0 0 8px 0; font-size: 36px; color: #4facfe;">🕌 Jummah Mubarak</h1><p style="margin: 0; font-size: 18px; color: #00f2fe; font-weight: 600;">May your Friday be blessed</p></div><p style="margin: 0 0 16px 0;">As-salamu alaykum [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); color: #ffffff; padding: 20px; margin: 24px 0; border-radius: 8px; text-align: center;"><p style="margin: 0 0 8px 0; font-size: 16px; font-weight: 500;">May Allah accept your prayers and grant you His blessings.</p><p style="margin: 0; font-size: 14px; font-style: italic;">Remember me in your duas.</p></div><p style="margin: 0 0 16px 0;">Wa alaykumu s-salam,<br>[SIGNATURE]</p></div></body></html>
```

### templates/meeting.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;"><p style="margin: 0 0 16px 0;">Hi [NAME],</p><p style="margin: 0 0 16px 0;">I'd like to schedule a meeting to discuss [TOPIC].</p><div style="background-color: #f8f9fa; padding: 16px; margin: 16px 0; border-radius: 4px;"><p style="margin: 0 0 8px 0; font-weight: 600;">Meeting Details:</p><p style="margin: 0 0 4px 0;"><strong>Date:</strong> [DATE]</p><p style="margin: 0 0 4px 0;"><strong>Time:</strong> [TIME]</p><p style="margin: 0 0 4px 0;"><strong>Duration:</strong> [DURATION]</p><p style="margin: 0;"><strong>Location:</strong> [LOCATION]</p></div><p style="margin: 0 0 16px 0;">Please let me know if this works for you.</p><p style="margin: 0 0 16px 0;">Best regards,<br>[SIGNATURE]</p></body></html>
```

### templates/multi-paragraph.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;"><p style="margin: 0 0 16px 0;">Hi [NAME],</p><p style="margin: 0 0 16px 0;">[PARAGRAPH_1]</p><p style="margin: 0 0 16px 0;">[PARAGRAPH_2]</p><p style="margin: 0 0 16px 0;">[PARAGRAPH_3]</p><p style="margin: 0 0 16px 0;">Best regards,<br>[SIGNATURE]</p></body></html>
```

### templates/new-year.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);"><div style="background-color: #ffffff; border-radius: 12px; padding: 32px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);"><div style="text-align: center; margin-bottom: 24px;"><h1 style="margin: 0 0 8px 0; font-size: 42px; color: #667eea;">🎆 Happy New Year! 🎊</h1><p style="margin: 0; font-size: 20px; color: #764ba2; font-weight: 600;">[YEAR]</p></div><p style="margin: 0 0 16px 0;">Dear [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: #ffffff; padding: 24px; margin: 24px 0; border-radius: 8px; text-align: center;"><p style="margin: 0 0 12px 0; font-size: 24px;">✨ 🥂 🎉</p><p style="margin: 0; font-size: 16px; font-weight: 500;">Wishing you a year filled with success, happiness, and new opportunities!</p></div><p style="margin: 0 0 16px 0;">Cheers to new beginnings,<br>[SIGNATURE]</p></div></body></html>
```

### templates/newsletter.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;"><div style="text-align: center; margin-bottom: 32px; padding-bottom: 16px; border-bottom: 2px solid #007bff;"><h1 style="margin: 0 0 8px 0; font-size: 28px; color: #007bff;">[NEWSLETTER_TITLE]</h1><p style="margin: 0; color: #6c757d;">[DATE]</p></div><h2 style="margin: 0 0 12px 0; font-size: 20px; color: #333;">[SECTION_1_TITLE]</h2><p style="margin: 0 0 24px 0;">[SECTION_1_CONTENT]</p><h2 style="margin: 0 0 12px 0; font-size: 20px; color: #333;">[SECTION_2_TITLE]</h2><p style="margin: 0 0 24px 0;">[SECTION_2_CONTENT]</p><div style="text-align: center; margin-top: 32px; padding-top: 16px; border-top: 1px solid #dee2e6;"><p style="margin: 0; font-size: 14px; color: #6c757d;">Thanks for reading!</p></div></body></html>
```

### templates/ramadan.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);"><div style="background-color: #ffffff; border-radius: 12px; padding: 32px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);"><div style="text-align: center; margin-bottom: 24px;"><h1 style="margin: 0 0 8px 0; font-size: 36px; color: #667eea;">🌙 Ramadan Mubarak</h1><p style="margin: 0; font-size: 18px; color: #764ba2; font-style: italic;">May this blessed month bring peace and prosperity</p></div><p style="margin: 0 0 16px 0;">Dear [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: #ffffff; padding: 20px; margin: 24px 0; border-radius: 8px; text-align: center;"><p style="margin: 0; font-size: 16px; font-weight: 500;">May Allah accept your fasts, forgive your sins, and answer your prayers.</p></div><p style="margin: 0 0 16px 0;">Wishing you and your family a blessed Ramadan.</p><p style="margin: 0 0 16px 0;">Warm regards,<br>[SIGNATURE]</p></div></body></html>
```

### templates/status-update.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;"><p style="margin: 0 0 16px 0;">Hi [NAME],</p><p style="margin: 0 0 16px 0;">Here's an update on [PROJECT_NAME]:</p><div style="background-color: #d4edda; border-left: 4px solid #28a745; padding: 16px; margin: 16px 0; border-radius: 4px;"><p style="margin: 0 0 8px 0; font-weight: 600; color: #155724;">✓ Completed</p><p style="margin: 0;">[COMPLETED_ITEMS]</p></div><div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 16px; margin: 16px 0; border-radius: 4px;"><p style="margin: 0 0 8px 0; font-weight: 600; color: #856404;">⚠ In Progress</p><p style="margin: 0;">[IN_PROGRESS_ITEMS]</p></div><div style="background-color: #f8d7da; border-left: 4px solid #dc3545; padding: 16px; margin: 16px 0; border-radius: 4px;"><p style="margin: 0 0 8px 0; font-weight: 600; color: #721c24;">✗ Blocked</p><p style="margin: 0;">[BLOCKED_ITEMS]</p></div><p style="margin: 0 0 16px 0;">Next steps: [NEXT_STEPS]</p><p style="margin: 0 0 16px 0;">Best regards,<br>[SIGNATURE]</p></body></html>
```

### templates/thank-you.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px; background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);"><div style="background-color: #ffffff; border-radius: 12px; padding: 32px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);"><div style="text-align: center; margin-bottom: 24px;"><h1 style="margin: 0 0 8px 0; font-size: 36px; color: #a8edea; text-shadow: 2px 2px 4px rgba(0,0,0,0.1);">🙏 Thank You</h1><p style="margin: 0; font-size: 18px; color: #fed6e3; font-weight: 600; text-shadow: 1px 1px 2px rgba(0,0,0,0.1);">Your kindness means the world</p></div><p style="margin: 0 0 16px 0;">Dear [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><div style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); color: #ffffff; padding: 20px; margin: 24px 0; border-radius: 8px; text-align: center;"><p style="margin: 0; font-size: 16px; font-weight: 500; text-shadow: 1px 1px 2px rgba(0,0,0,0.2);">I truly appreciate your support and generosity.</p></div><p style="margin: 0 0 16px 0;">With sincere gratitude,<br>[SIGNATURE]</p></div></body></html>
```

### templates/welcome.html

```html
<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head><body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;"><div style="text-align: center; margin-bottom: 32px;"><h1 style="margin: 0 0 16px 0; font-size: 32px; color: #28a745;">🎉 Welcome!</h1><p style="margin: 0; font-size: 18px; color: #6c757d;">We're excited to have you on board</p></div><p style="margin: 0 0 16px 0;">Hi [NAME],</p><p style="margin: 0 0 16px 0;">[MESSAGE]</p><div style="text-align: center; margin: 24px 0;"><a href="[GET_STARTED_URL]" style="display: inline-block; background-color: #28a745; color: #ffffff; text-decoration: none; padding: 12px 24px; border-radius: 6px; font-weight: 500;">Get Started</a></div><p style="margin: 0 0 16px 0;">Best regards,<br>[SIGNATURE]</p></body></html>
```

