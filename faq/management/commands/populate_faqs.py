from django.core.management.base import BaseCommand

from faq.models import FAQ
from faq.utils import generate_faq_embeddings

SAMPLE_FAQS = [
    {
        "question": "What are your business hours?",
        "answer": "We are open Monday through Friday from 9:00 AM to 6:00 PM EST. We are closed on weekends and major holidays.",
    },
    {
        "question": "How do I reset my password?",
        "answer": "To reset your password, click the 'Forgot Password' link on the login page. You'll receive an email with instructions to create a new password.",
    },
    {
        "question": "What payment methods do you accept?",
        "answer": "We accept Visa, MasterCard, American Express, PayPal, and bank transfers. All payments are processed securely through our payment gateway.",
    },
    {
        "question": "How long does shipping take?",
        "answer": "Standard shipping typically takes 3-5 business days within the continental US. Express shipping (1-2 business days) is available for an additional fee.",
    },
    {
        "question": "What is your return policy?",
        "answer": "We offer a 30-day return policy for unused items in original packaging. Contact customer service for a return authorization number before sending any items back.",
    },
    {
        "question": "How can I track my order?",
        "answer": "Once your order ships, you'll receive a tracking number via email. You can use this number on our website or the carrier's website to track your package.",
    },
    {
        "question": "Do you ship internationally?",
        "answer": "Yes, we ship to most countries worldwide. International shipping times vary by destination, typically 7-14 business days. Additional customs fees may apply.",
    },
    {
        "question": "How do I cancel my subscription?",
        "answer": "You can cancel your subscription anytime by logging into your account, going to 'Subscription Settings,' and clicking 'Cancel Subscription.' Changes take effect at the end of your billing cycle.",
    },
    {
        "question": "What is your privacy policy?",
        "answer": "We take your privacy seriously. We never sell your personal information to third parties. You can read our full privacy policy on our website.",
    },
    {
        "question": "How do I contact customer support?",
        "answer": "You can reach our customer support team via email at support@example.com, through our website's chat feature, or by calling 1-800-EXAMPLE during business hours.",
    },
    {
        "question": "Do you offer a warranty?",
        "answer": "Yes, all our products come with a 1-year limited warranty covering manufacturing defects. Extended warranty options are available for purchase.",
    },
    {
        "question": "What is your bulk ordering policy?",
        "answer": "We offer special pricing for bulk orders over 100 units. Contact our sales team at sales@example.com for a custom quote.",
    },
    {
        "question": "How do I update my billing information?",
        "answer": "Log into your account, go to 'Payment Settings,' and click 'Edit' next to your payment method to update your billing information.",
    },
    {
        "question": "Do you offer gift cards?",
        "answer": "Yes, digital gift cards are available for purchase on our website. They can be sent instantly via email or scheduled for a future date.",
    },
    {
        "question": "What is your price match policy?",
        "answer": "We match prices from authorized retailers for identical items. Submit price match requests through our customer service team with proof of the lower price.",
    },
    {
        "question": "How do I report a technical issue?",
        "answer": "For technical issues, please visit our support portal and submit a ticket with details about the problem, including any error messages and screenshots.",
    },
    {
        "question": "What are the system requirements?",
        "answer": "Our software requires Windows 10/11 or macOS 10.15+, 8GB RAM minimum (16GB recommended), and 2GB free disk space. Check our website for full specifications.",
    },
    {
        "question": "How do I upgrade my account?",
        "answer": "To upgrade your account, go to 'Account Settings,' select 'Upgrade Plan,' and choose your desired plan. Changes take effect immediately.",
    },
    {
        "question": "What is your data backup policy?",
        "answer": "We perform daily automated backups of all customer data, retained for 30 days. Enterprise customers can request longer retention periods.",
    },
    {
        "question": "How do I export my data?",
        "answer": "You can export your data in CSV or JSON format from the 'Data Management' section of your account settings. Exports are processed within 24 hours.",
    },
    {
        "question": "What security measures do you have in place?",
        "answer": "We use industry-standard SSL encryption, regular security audits, and two-factor authentication. All data is stored in secure, encrypted databases.",
    },
    {
        "question": "Do you offer training sessions?",
        "answer": "Yes, we offer free weekly webinars and paid personalized training sessions. Check our training calendar for upcoming sessions.",
    },
    {
        "question": "How do I add users to my account?",
        "answer": "Admin users can add team members by going to 'User Management' and clicking 'Add User.' Enter their email and select appropriate permissions.",
    },
    {
        "question": "What is your maintenance schedule?",
        "answer": "Regular maintenance is performed during off-peak hours, typically Sundays 2-4 AM EST. Emergency maintenance is announced with minimum 2 hours notice.",
    },
    {
        "question": "How do I set up notifications?",
        "answer": "Customize your notification preferences in 'Account Settings' > 'Notifications.' You can choose email, SMS, or in-app notifications for different events.",
    },
    {
        "question": "What are your supported languages?",
        "answer": "Our platform is available in English, Spanish, French, German, and Japanese. Additional language support is planned for future releases.",
    },
    {
        "question": "How do I report a bug?",
        "answer": "Use our bug reporting form in the support portal. Include steps to reproduce the issue, expected vs. actual behavior, and any relevant screenshots.",
    },
    {
        "question": "What is your refund policy?",
        "answer": "Refunds are processed within 5-7 business days of approved returns. Original shipping charges are non-refundable unless the item was defective.",
    },
    {
        "question": "How do I change my email address?",
        "answer": "To change your email, go to 'Account Settings' > 'Profile,' click 'Edit' next to your email. A verification link will be sent to the new address.",
    },
    {
        "question": "What is your cookie policy?",
        "answer": "We use essential cookies for site functionality and optional analytics cookies. You can manage cookie preferences in your browser settings.",
    },
    {
        "question": "Do you have an affiliate program?",
        "answer": "Yes, our affiliate program offers 10% commission on referred sales. Apply through the affiliate portal on our website.",
    },
    {
        "question": "How do I delete my account?",
        "answer": "Account deletion requests can be submitted through 'Account Settings' > 'Privacy.' Data is permanently deleted after a 30-day grace period.",
    },
    {
        "question": "What is your API rate limit?",
        "answer": "Free tier: 1000 requests/day. Premium: 10,000 requests/day. Enterprise: Custom limits available. Contact sales for details.",
    },
    {
        "question": "How do I integrate with other tools?",
        "answer": "We offer native integrations with popular platforms and a REST API for custom integrations. Documentation is available in our developer portal.",
    },
    {
        "question": "What is your SLA?",
        "answer": "We guarantee 99.9% uptime for premium users. Standard support response within 24 hours, premium support within 4 hours.",
    },
    {
        "question": "How do I customize my dashboard?",
        "answer": "Drag and drop widgets to rearrange your dashboard. Click the gear icon on any widget to customize its settings and appearance.",
    },
    {
        "question": "What reports are available?",
        "answer": "Standard reports include usage analytics, performance metrics, and user activity. Custom reports can be created in the reporting module.",
    },
    {
        "question": "How do I schedule automatic backups?",
        "answer": "Configure backup schedules in 'Settings' > 'Backup & Recovery.' Choose frequency, retention period, and storage location.",
    },
    {
        "question": "What is your escalation process?",
        "answer": "Support tickets are automatically escalated based on severity and time without resolution. Premium users can request immediate escalation.",
    },
    {
        "question": "How do I set up SSO?",
        "answer": "Single Sign-On setup is available for Enterprise plans. We support SAML 2.0 and OAuth 2.0. Contact support for configuration assistance.",
    },
    {
        "question": "What compliance certifications do you have?",
        "answer": "We are SOC 2 Type II certified and GDPR compliant. Additional compliance documentation is available upon request.",
    },
    {
        "question": "How do I enable two-factor authentication?",
        "answer": "Go to 'Security Settings,' click 'Enable 2FA,' and follow the setup wizard. We support authenticator apps and SMS verification.",
    },
    {
        "question": "What is your disaster recovery plan?",
        "answer": "We maintain redundant systems across multiple geographic regions with automatic failover. Recovery time objective (RTO) is 4 hours.",
    },
    {
        "question": "How do I set up automated workflows?",
        "answer": "Use our workflow builder in 'Automation Settings' to create custom triggers and actions. Templates are available for common scenarios.",
    },
    {
        "question": "What is your mobile app functionality?",
        "answer": "Our mobile apps (iOS/Android) support core features including notifications, basic editing, and report viewing. Full feature parity planned.",
    },
    {
        "question": "How do I generate API keys?",
        "answer": "Navigate to 'Developer Settings' > 'API Keys' and click 'Generate New Key.' Set appropriate permissions and expiration date.",
    },
    {
        "question": "What are your supported file formats?",
        "answer": "We support uploads of PDF, DOCX, XLSX, CSV, JPG, PNG, and MP4 files. Maximum file size is 25MB per file.",
    },
    {
        "question": "How do I set up email templates?",
        "answer": "Create and manage email templates in 'Communication Settings.' Use variables for personalization and preview before saving.",
    },
    {
        "question": "What is your incident response time?",
        "answer": "Critical incidents: 15 minutes. High priority: 1 hour. Medium: 4 hours. Low: 24 hours. Status updates posted to our status page.",
    },
    {
        "question": "How do I access historical data?",
        "answer": "Historical data is available in the 'Archives' section. Use filters to search by date range, type, and other attributes.",
    },
    {
        "question": "What are your bandwidth limits?",
        "answer": "Free tier: 10GB/month. Premium: 100GB/month. Enterprise: Custom limits. Overage charges apply beyond included limits.",
    },
    {
        "question": "How do I set up custom domains?",
        "answer": "Enterprise users can configure custom domains in 'Domain Settings.' Add DNS records and submit for SSL certificate provisioning.",
    },
    {
        "question": "What analytics do you provide?",
        "answer": "Built-in analytics include user engagement, performance metrics, and usage patterns. Data can be exported or accessed via API.",
    },
]


class Command(BaseCommand):
    help = "Populates the database with sample FAQ entries"

    def handle(self, *args, **options):
        # Delete existing FAQs
        FAQ.objects.all().delete()
        self.stdout.write("Deleted existing FAQs")

        # Create new FAQs
        created_count = 0
        for faq_data in SAMPLE_FAQS:
            FAQ.objects.create(question=faq_data["question"], answer=faq_data["answer"])
            created_count += 1

        self.stdout.write(f"Created {created_count} new FAQs")

        # Generate embeddings
        self.stdout.write("Generating embeddings...")
        generate_faq_embeddings()
        self.stdout.write(
            self.style.SUCCESS("Successfully populated FAQs with embeddings")
        )
