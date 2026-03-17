import random
import os

# 10 software products
PRODUCTS = [
    "CloudSync Pro", "DataVault Enterprise", "TeamFlow Workspace",
    "AnalyticsHub Premium", "SecureGuard Suite", "CodeDeploy Manager",
    "CustomerVoice CRM", "InvoiceStream", "ProjectPulse", "AutoScale Infrastructure"
]

# Conversation templates
OPENINGS = [
    "Sales Rep: Good morning! Thanks for taking the time to speak with me today. How are you doing?",
    "Sales Rep: Hi there! I really appreciate you joining this call. How's your day going so far?",
    "Sales Rep: Hello! Thanks for scheduling this time with us. How are things on your end?",
    "Sales Rep: Good afternoon! Great to connect with you today. How have things been?",
]

DISCOVERY = [
    "Prospect: We're currently facing some challenges with {pain_point}.\nSales Rep: I completely understand. That's actually a common issue we help solve. Can you tell me more about your current setup?",
    "Prospect: Our main concern is {pain_point}. It's been causing some friction.\nSales Rep: That makes sense. Many of our clients had similar concerns before switching to our solution.",
    "Prospect: We're looking to improve {pain_point}. What can you tell me about your product?\nSales Rep: Great question! Let me walk you through how we address that specific issue.",
]

PAIN_POINTS = [
    "data security and compliance",
    "team collaboration across remote offices",
    "scaling our infrastructure efficiently",
    "manual processes that waste time",
    "integration with our existing tools",
    "visibility into project progress",
    "customer engagement tracking",
    "invoice processing delays",
    "deployment automation",
    "cost management and optimization"
]

DEMO_SECTIONS = [
    "Sales Rep: Let me share my screen and show you the dashboard. As you can see here, this is the main interface.\nProspect: Okay, that looks pretty intuitive.\nSales Rep: Yes, we designed it with user experience in mind. Now, if I click here...",
    "Sales Rep: One of our most powerful features is right here. This allows you to automate what currently takes hours.\nProspect: Interesting. How does that work exactly?\nSales Rep: Great question. It uses intelligent workflows that...",
    "Sales Rep: I want to highlight this reporting feature. It gives you real-time insights.\nProspect: That could be really useful for our monthly reviews.\nSales Rep: Absolutely. Many clients use it exactly that way.",
]

OBJECTIONS = [
    "Prospect: This looks good, but I'm concerned about the pricing. It seems higher than what we budgeted.\nSales Rep: I understand budget is always a consideration. Let me ask - what's the cost of not solving this problem?",
    "Prospect: We're already using another solution. Why should we switch?\nSales Rep: That's a fair question. Many of our current clients came from that platform. The main differentiators are...",
    "Prospect: I'll need to discuss this with my team before making any decisions.\nSales Rep: Of course, that makes perfect sense. What concerns do you think they might have?",
    "Prospect: The implementation timeline seems lengthy. We need something faster.\nSales Rep: I appreciate that urgency. Let me explain our rapid deployment option...",
]

CLOSINGS = [
    "Sales Rep: Based on everything we've discussed, I think {product} would be a great fit. What do you think?\nProspect: I agree, this could work well for us. What are the next steps?\nSales Rep: Excellent! I'll send over a detailed proposal and we can schedule a follow-up to review it.",
    "Sales Rep: So, would you like to move forward with a trial period?\nProspect: Yes, I think that would be a good way to test it out.\nSales Rep: Perfect! I'll get that set up for you today and send over the access details.",
    "Sales Rep: Are there any other questions I can answer for you today?\nProspect: No, I think you've covered everything. I need to think it over.\nSales Rep: Absolutely. I'll follow up with you next week to see where your thinking is at.",
]

def generate_transcript(file_num):
    product = random.choice(PRODUCTS)
    pain_point = random.choice(PAIN_POINTS)

    transcript = []
    transcript.append(f"Sales Call Transcript #{file_num}")
    transcript.append(f"Product: {product}")
    transcript.append(f"Duration: {random.randint(25, 35)} minutes")
    transcript.append(f"Date: 2026-{random.randint(1,3):02d}-{random.randint(1,28):02d}")
    transcript.append("\n" + "="*50 + "\n")

    # Opening
    transcript.append(random.choice(OPENINGS))
    transcript.append(f"Prospect: I'm doing well, thanks for asking.\n")

    # Introduction
    transcript.append(f"Sales Rep: Great! So I know we have about 30 minutes together. I'd love to learn about your needs and show you how {product} can help.")
    transcript.append(f"Prospect: Sounds good. I've been researching solutions in this space.\n")

    # Discovery
    discovery = random.choice(DISCOVERY).format(pain_point=pain_point)
    transcript.append(discovery)
    transcript.append(f"Prospect: Sure. We have about {random.randint(50, 500)} users and we're growing quickly.\n")

    # Value proposition
    transcript.append(f"Sales Rep: Perfect. {product} is specifically designed for growing companies like yours. Let me tell you about our key features.")
    transcript.append(f"Prospect: I'm particularly interested in {pain_point}.")
    transcript.append("Sales Rep: Absolutely, that's one of our strongest areas. Let me show you.\n")

    # Demo sections
    for _ in range(random.randint(2, 4)):
        transcript.append(random.choice(DEMO_SECTIONS))

    # Pricing discussion
    transcript.append(f"\nProspect: This looks promising. What does pricing look like?")
    transcript.append(f"Sales Rep: For a company your size, we typically see investments between ${random.randint(5, 50)}K and ${random.randint(60, 150)}K annually, depending on the features you need.")

    # Objection handling
    if random.random() > 0.3:
        transcript.append("\n" + random.choice(OBJECTIONS))

    # Additional discussion
    transcript.append("\nProspect: Can you tell me more about the implementation process?")
    transcript.append(f"Sales Rep: Absolutely. Most clients are fully up and running within {random.randint(2, 8)} weeks. We provide dedicated support throughout.")
    transcript.append("Prospect: That's reasonable. And what about training for our team?")
    transcript.append("Sales Rep: We include comprehensive training as part of the package. Both live sessions and on-demand resources.\n")

    # Closing
    transcript.append(random.choice(CLOSINGS).format(product=product))
    transcript.append("\nSales Rep: Thanks so much for your time today. I'll be in touch soon!")
    transcript.append("Prospect: Thank you, talk to you later.")

    return "\n".join(transcript)

# Create output directory
output_dir = "/Users/jonathan.roberts/Development/auto-embeddings-demo/sales_transcripts"
os.makedirs(output_dir, exist_ok=True)

# Generate 500 transcripts
print("Generating 500 sales transcripts...")
for i in range(1, 501):
    transcript = generate_transcript(i)
    filename = f"{output_dir}/transcript_{i:04d}.txt"
    with open(filename, 'w') as f:
        f.write(transcript)
    if i % 50 == 0:
        print(f"Generated {i} transcripts...")

print(f"Done! All 500 transcripts saved to {output_dir}")
