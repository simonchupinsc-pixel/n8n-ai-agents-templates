n8n Open-Source AI Agent Templates

A collection of production-ready, open-source AI agent workflows and automation blueprints built for n8n. Designed for self-hosted and cloud n8n instances, these templates demonstrate how to orchestrate multi-step reasoning, tool calling, and structured JSON extraction using Anthropic's Claude models.

🚀 Included Workflows

1. Autonomous Technical Research Agent (ai-research-agent-workflow.json)

An autonomous research agent capable of gathering context and synthesizing structured engineering briefings.

Trigger: Manual Trigger (easily adaptable to Webhook, Schedule, or Slack triggers).

Model: Anthropic Claude (claude-sonnet-4-20250514).

Tools & Capabilities: Equipped with external knowledge lookup tools (Wikipedia tool included by default) and structured markdown output formatting.

Use Case: Automated market research, technical documentation synthesis, and daily topic briefings.

2. Automated Ticket Triage & Structured JSON Router (ticket-triage-json-agent-workflow.json)

A webhook-driven classification agent that processes incoming support requests and enforces strict JSON schema outputs for downstream routing.

Trigger: POST Webhook (/ticket-triage).

Model: Anthropic Claude (claude-sonnet-4-20250514) with low temperature (0.1) for deterministic classification.

Tools & Capabilities: Uses n8n's Structured Output Parser to guarantee valid JSON fields (category, priority, summary, suggested_reply).

Use Case: Customer support automation, CRM routing, and automated incident triage.

🛠️ Prerequisites

n8n (v1.70.0 or higher recommended, self-hosted or n8n Cloud)

Anthropic API Key (configured in your n8n credentials)

📥 How to Import & Use

Download the desired .json workflow file from this repository.

Open your n8n dashboard and create a new workflow.

Click the Options menu (...) in the top-right corner and select Import from File....

Select the downloaded .json file.

Open the Anthropic Chat Model node and select or create your Anthropic API credentials.

Test the workflow using the Test workflow button or by sending a test payload to the webhook URL.

🤝 Contributing

Contributions, new agent blueprints, and custom tool integrations are welcome! Feel free to open an issue or submit a pull request with your own n8n JSON templates.

📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
