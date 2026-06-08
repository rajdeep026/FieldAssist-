import re

with open('route.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern to find the closing div of my new drawer, followed immediately by the leftover original text
# The leftover text looks like: <div class="insight-text"><strong>...</strong></div></div>\n      </div>
# OR maybe something else if there were multiple rows originally. Let's just find the exact text between the end of my new insight-drawer (which is `</div>\n      </div>` or similar) and `<div class="card-body">` and replace it with just `</div>\n      <div class="card-body">` ?

# Let's inspect what's exactly between the end of my script's output and card-body.
# My script returned: `      </div>`
# In the HTML, it looks like:
# ```
#         <div class="insight-suggest" style="margin-bottom:8px;">"Last month 24 units aaye the — ab tak 18-20 bik gaye honge, aaj reorder kar dete hain?"</div>
#       </div><div class="insight-text"><strong>Maggie Noodles not ordered in 30 days — restock now.</strong></div></div>
#       </div>
#       <div class="card-body">
# ```
# We want to replace `</div><div class="insight-text">.*?</div></div>\s*</div>\s*<div class="card-body">`
# with `</div>\n      <div class="card-body">`

# Wait, what if the original had multiple rows?
# We can just match from `</div>` at the end of the new drawer, down to `<div class="card-body">`, ignoring everything in between.
# Let's be precise. My new drawer ends with `      </div>`.
# So let's replace `(      </div>)<div class="insight-text">.*?</div></div>\s*</div>\s*<div class="card-body">` with `\1\n      <div class="card-body">`

pattern = re.compile(r'(      </div>)<div class="insight-text">.*?</div></div>\s*</div>\s*<div class="card-body">', re.DOTALL)
content, count = pattern.subn(r'\1\n      <div class="card-body">', content)
print(f"Fixed {count} instances of the generic leftover text.")

# There might be other variations. Let's run a broader cleanup:
# Replace `      </div>.*?<div class="card-body">` where `.*?` does NOT contain `class="card-body"`
# wait, my new drawer is `<div class="insight-drawer" ...> ... </div>`

# Safer approach: find all occurrences of the dangling markup
# If we look at store 1: `</div><div class="insight-text"><strong>Maggie Noodles not ordered in 30 days — restock now.</strong></div></div>\n      </div>\n      <div class="card-body">`
# Store 2 had: `</div><div class="insight-text"><strong>Credit overdue for 2 months — collect ₹3,200 today.</strong></div></div>\n      </div>\n      <div class="card-body">`
pattern2 = re.compile(r'      </div>\s*<div class="insight-text">.*?</div></div>\s*</div>\s*<div class="card-body">', re.DOTALL)
content, count2 = pattern2.subn(r'      </div>\n      <div class="card-body">', content)
print(f"Fixed {count2} instances of pattern 2.")

# What if it was `<div class="insight-text">` without spaces?
pattern3 = re.compile(r'</div><div class="insight-text">.*?</div></div>\s*</div>\s*<div class="card-body">', re.DOTALL)
content, count3 = pattern3.subn(r'</div>\n      <div class="card-body">', content)
print(f"Fixed {count3} instances of pattern 3.")

# Just to be absolutely sure, we can find the end of `insight-suggest` block and clean up to `card-body`.
pattern4 = re.compile(r'(<div class="insight-suggest"[^>]*>.*?</div>\n      </div>).*?<div class="card-body">', re.DOTALL)
content, count4 = pattern4.subn(r'\1\n      <div class="card-body">', content)
print(f"Fixed {count4} instances of pattern 4.")

with open('route.html', 'w', encoding='utf-8') as f:
    f.write(content)
