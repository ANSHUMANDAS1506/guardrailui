"""
LLM Ops Console - Complete Integrated Application
Private LLM Training & Evaluation Platform
Enterprise-ready Streamlit application
"""

import streamlit as st
import pandas as pd
import json
from datetime import datetime

# ==================== PAGE CONFIGURATION ====================
st.set_page_config(page_title="LLM Ops Console", layout="wide", page_icon="🔐")


# ==================== SESSION STATE MANAGEMENT ====================
def init_session():
    """Initialize session state with default values"""
    defaults = {
        "authenticated": False,
        "user": None,
        "selected_model": None,
        "training_draft": {},
        "current_step": 0,
        "datasets": [],
        "experiments": [],
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# ==================== AUTHENTICATION MODULE ====================
def login_page():
    """Display login page with authentication form"""

    # Add some styling for the login page
    st.markdown(
        """
    <style>
        .login-container {
            max-width: 400px;
            margin: 0 auto;
            padding: 40px;
            background: white;
            border-radius: 10px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }
        .title {
            text-align: center;
            color: #1E3A8A;
            margin-bottom: 30px;
        }
    </style>
    """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    st.markdown('<h1 class="title">🔐 LLM Ops Console</h1>', unsafe_allow_html=True)

    with st.form("login_form"):
        username = st.text_input("Username", placeholder="Enter your username")
        password = st.text_input(
            "Password", type="password", placeholder="Enter your password"
        )
        submit = st.form_submit_button("Login", use_container_width=True)

        if submit:
            if username and password:
                # In production, replace with proper authentication (Azure AD, OAuth, etc.)
                st.session_state.authenticated = True
                st.session_state.user = username
                st.success(f"Welcome, {username}!")
                st.rerun()
            else:
                st.error("Please enter both username and password")

    # Demo credentials note
    st.markdown("---")
    st.caption("Demo: Enter any username/password to proceed")
    st.markdown("</div>", unsafe_allow_html=True)


# ==================== HOME PAGE MODULE ====================
def homepage():
    """Display home dashboard with overview metrics"""
    st.header("Welcome to LLM Ops Console 👋")

    # Welcome message
    st.markdown(f"""
    Welcome back, **{st.session_state.user}**! This platform provides enterprise-grade tools for:
    - 📁 **Uploading & managing** private datasets securely
    - 🧠 **Fine-tuning and evaluating** foundation models
    - 📊 **Monitoring experiments** with detailed logs and metrics
    - 🚀 **Managing training runs** with multi-step wizards
    """)

    # Key metrics
    st.subheader("Platform Overview")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Active Datasets", "12", "+2 this month")
    with col2:
        st.metric("Available Models", "7", "3 fine-tuned")
    with col3:
        st.metric("Running Experiments", "4", "2 pending")
    with col4:
        st.metric("Total Training Runs", "31", "+8% success rate")

    # Recent activity
    st.subheader("Recent Activity")

    activity_data = pd.DataFrame(
        {
            "Time": ["10:30 AM", "Yesterday", "2 days ago", "Last week"],
            "Activity": [
                "Training run EXP-105 started",
                "Dataset Finance_QA_v2 uploaded",
                "Model evaluation completed",
                "New user onboarded",
            ],
            "Status": ["🟢 Running", "✅ Complete", "✅ Complete", "✅ Complete"],
        }
    )

    st.dataframe(activity_data, use_container_width=True, hide_index=True)

    # Quick actions
    st.subheader("Quick Actions")
    quick_col1, quick_col2, quick_col3 = st.columns(3)

    with quick_col1:
        if st.button("📤 Upload Dataset", use_container_width=True):
            st.session_state.current_tab = 1  # Switch to datasets tab
            st.rerun()

    with quick_col2:
        if st.button("🚀 Start Training", use_container_width=True):
            st.session_state.current_tab = 4  # Switch to training runs tab
            st.rerun()

    with quick_col3:
        if st.button("📊 View Experiments", use_container_width=True):
            st.session_state.current_tab = 5  # Switch to experiments tab
            st.rerun()


# ==================== DATASETS PAGE MODULE ====================
def datasets_page():
    """Display datasets management page"""
    st.header("📁 Data Set Management")

    # Dataset upload section
    with st.expander("📤 Upload New Dataset", expanded=False):
        upload_col1, upload_col2 = st.columns(2)

        with upload_col1:
            dataset_name = st.text_input(
                "Dataset Name", placeholder="e.g., Finance_QA_v3"
            )
            dataset_type = st.selectbox(
                "Dataset Type", ["Q&A", "Conversation", "Document", "Code"]
            )

        with upload_col2:
            file_upload = st.file_uploader(
                "Choose files",
                type=["csv", "json", "txt", "parquet"],
                accept_multiple_files=True,
            )
            privacy_level = st.selectbox(
                "Privacy Level", ["Internal", "Confidential", "Restricted"]
            )

        if st.button("Upload Dataset", type="primary"):
            if dataset_name and file_upload:
                st.success(f"Dataset '{dataset_name}' uploaded successfully!")
            else:
                st.warning("Please provide both a dataset name and files to upload")

    # Available datasets table
    st.subheader("Available Data Sets")

    datasets = pd.DataFrame(
        {
            "Name": [
                "Finance_QA_v1",
                "HR_Policies",
                "Support_FAQ",
                "Legal_Docs",
                "Technical_Manual",
            ],
            "Type": ["Q&A", "Document", "Q&A", "Document", "Document"],
            "Records": [1200, 340, 560, 890, 450],
            "Size": ["2.4 GB", "150 MB", "890 MB", "3.1 GB", "1.2 GB"],
            "Last Updated": [
                "2025-01-10",
                "2025-01-12",
                "2025-01-14",
                "2025-01-08",
                "2025-01-05",
            ],
            "Status": ["✅ Ready", "✅ Ready", "🔄 Processing", "✅ Ready", "✅ Ready"],
        }
    )

    # Interactive dataframe
    edited_df = st.data_editor(
        datasets,
        use_container_width=True,
        hide_index=True,
        disabled=["Name", "Records", "Size", "Last Updated"],
        column_config={
            "Status": st.column_config.SelectboxColumn(
                "Status",
                help="Dataset status",
                options=["✅ Ready", "🔄 Processing", "⚠️ Needs Review", "❌ Error"],
                required=True,
            )
        },
    )

    # Dataset selection for training
    st.subheader("Training Data Selection")

    selected_datasets = st.multiselect(
        "Select datasets to include in training runs",
        datasets["Name"].tolist(),
        default=["Finance_QA_v1", "HR_Policies"],
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button(
            "⬇️ Export Selected",
            help="Export selected datasets for external use",
            use_container_width=True,
        )

    with col2:
        if st.button("🗑️ Archive Selected", type="secondary", use_container_width=True):
            st.info(f"Archive initiated for {len(selected_datasets)} dataset(s)")

    with col3:
        if selected_datasets:
            st.success(f"{len(selected_datasets)} dataset(s) selected for training")
        else:
            st.warning("No datasets selected")


# ==================== MODELS PAGE MODULE ====================
def models_page():
    """Display models catalog and management"""
    st.header("🧠 Model Catalog")

    # Model family selection
    model_family = st.radio(
        "Model Family",
        ["Foundation Models", "Fine-tuned Models", "All Models"],
        horizontal=True,
    )

    # Models data
    models_data = pd.DataFrame(
        {
            "Model Name": [
                "Claude 3 Sonnet",
                "Titan Text Express",
                "LLaMA 2 Adapter",
                "GPT-4 Fine-tuned",
                "Jurassic-2 Professional",
                "Command R+",
            ],
            "Type": ["Base", "Base", "Fine-tuned", "Fine-tuned", "Base", "Base"],
            "Provider": ["Anthropic", "AWS", "Meta", "OpenAI", "AI21", "Cohere"],
            "Parameters": [
                "Unspecified",
                "Unspecified",
                "70B",
                "Unspecified",
                "Unspecified",
                "Unspecified",
            ],
            "Context Window": ["200K", "128K", "32K", "128K", "256K", "128K"],
            "Status": [
                "✅ Available",
                "✅ Available",
                "🔄 Training",
                "✅ Available",
                "⚠️ Limited",
                "✅ Available",
            ],
            "Last Updated": [
                "2025-01-07",
                "2025-01-06",
                "2025-01-08",
                "2025-01-05",
                "2025-01-04",
                "2025-01-03",
            ],
        }
    )

    # Filter based on selection
    if model_family == "Foundation Models":
        display_data = models_data[models_data["Type"] == "Base"]
    elif model_family == "Fine-tuned Models":
        display_data = models_data[models_data["Type"] == "Fine-tuned"]
    else:
        display_data = models_data

    # Display models
    st.dataframe(
        display_data,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Model Name": st.column_config.TextColumn(width="large"),
            "Status": st.column_config.SelectboxColumn(
                options=[
                    "✅ Available",
                    "🔄 Training",
                    "⚠️ Limited",
                    "🔧 Maintenance",
                    "❌ Unavailable",
                ]
            ),
        },
    )

    # Model details section
    st.subheader("Model Details")

    selected_model = st.selectbox(
        "Select a model to view details", models_data["Model Name"].tolist()
    )

    if selected_model:
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Model Card**")
            st.markdown("""
            - **Best for:** Enterprise Q&A, document analysis
            - **Training Data:** Mixed domain, publicly available + licensed
            - **Safety:** Constitutional AI, refusal training
            - **Limitations:** May not perform well on specialized domains
            """)

        with col2:
            st.markdown("**Performance Summary**")
            st.metric("Accuracy Score", "92%", "+3% from baseline")
            st.metric("Latency", "420ms", "p95")
            st.metric("Cost per 1K tokens", "$0.012")

        # Action buttons
        action_col1, action_col2, action_col3 = st.columns(3)

        with action_col1:
            if st.button("📊 Run Evaluation", use_container_width=True):
                st.session_state.selected_model = selected_model
                st.info(f"Preparing evaluation for {selected_model}")

        with action_col2:
            if st.button("🚀 Fine-tune", use_container_width=True):
                st.session_state.selected_model = selected_model
                st.session_state.current_tab = 4  # Go to training runs
                st.rerun()

        with action_col3:
            if st.button(
                "📥 Download Weights", use_container_width=True, disabled=True
            ):
                pass


# ==================== EVALUATIONS PAGE MODULE ====================
def evaluations_page():
    """Display model evaluations and metrics"""
    st.header("📊 Model Evaluation Dashboard")

    # Model selection and evaluation setup
    col1, col2 = st.columns(2)

    with col1:
        model_selection = st.selectbox(
            "Select Model",
            [
                "Claude 3 Sonnet",
                "Titan Text Express",
                "LLaMA 2 Adapter",
                "GPT-4 Fine-tuned",
                "All Models",
            ],
        )

    with col2:
        eval_type = st.selectbox(
            "Evaluation Type",
            [
                "Domain Q&A Accuracy",
                "Hallucination Rate",
                "Safety Compliance",
                "Latency Benchmark",
                "Cost Efficiency",
                "Custom Evaluation",
            ],
        )

    # Performance metrics
    st.subheader("Performance Metrics")

    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

    with metric_col1:
        st.metric("Accuracy", "87%", "+2.3%")

    with metric_col2:
        st.metric("F1 Score", "0.82", "+0.04")

    with metric_col3:
        st.metric("Avg Latency", "1.2s", "-0.3s")

    with metric_col4:
        st.metric("Tokens/Second", "1,250", "+120")

    # Performance charts
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.subheader("Accuracy Over Time")

        accuracy_data = pd.DataFrame(
            {
                "Week": ["W1", "W2", "W3", "W4", "W5"],
                "Accuracy": [0.72, 0.78, 0.83, 0.85, 0.87],
            }
        )

        st.line_chart(accuracy_data.set_index("Week"))

    with chart_col2:
        st.subheader("Latency Distribution")

        latency_data = pd.DataFrame(
            {
                "Percentile": ["p50", "p75", "p90", "p95", "p99"],
                "Latency (ms)": [850, 1050, 1250, 1450, 2100],
            }
        )

        st.bar_chart(latency_data.set_index("Percentile"))

    # Detailed evaluation results
    st.subheader("Detailed Evaluation Results")

    eval_results = pd.DataFrame(
        {
            "Test Case": [
                "Legal Q1",
                "Legal Q2",
                "Finance Q1",
                "Finance Q2",
                "Technical Q1",
                "Technical Q2",
                "HR Q1",
                "HR Q2",
            ],
            "Expected": [
                "Correct",
                "Correct",
                "Correct",
                "Correct",
                "Correct",
                "Correct",
                "Correct",
                "Correct",
            ],
            "Actual": [
                "Correct",
                "Partial",
                "Correct",
                "Correct",
                "Incorrect",
                "Correct",
                "Correct",
                "Partial",
            ],
            "Confidence": [0.92, 0.78, 0.95, 0.88, 0.65, 0.91, 0.94, 0.72],
            "Time Taken": [
                "1.1s",
                "1.4s",
                "0.9s",
                "1.2s",
                "1.8s",
                "1.0s",
                "1.1s",
                "1.3s",
            ],
        }
    )

    st.dataframe(eval_results, use_container_width=True)

    # Evaluation actions
    st.markdown("---")

    action_col1, action_col2, action_col3 = st.columns([1, 1, 2])

    with action_col1:
        st.button("🔄 Run New Evaluation", use_container_width=True)

    with action_col2:
        st.button("📥 Export Results", use_container_width=True)

    with action_col3:
        st.info(f"Evaluating: **{model_selection}** on **{eval_type}**")

        if eval_type == "Custom Evaluation":
            custom_dataset = st.file_uploader(
                "Upload custom evaluation dataset", type=["csv", "json"]
            )


# ==================== TRAINING RUNS MODULE ====================
def training_runs_page():
    """Display training run wizard and management"""
    st.header("🚀 Training Run Wizard")

    # Wizard steps
    steps = [
        "1️⃣ Define Task & Objective",
        "2️⃣ Select Base Model",
        "3️⃣ Configure Training Data",
        "4️⃣ Set Hyperparameters",
        "5️⃣ Define Evaluation Metrics",
        "6️⃣ Review & Launch",
    ]

    # Step navigation
    current_step = st.selectbox(
        "Training Configuration Step",
        steps,
        index=st.session_state.get("current_step", 0),
    )

    step_index = steps.index(current_step)
    st.session_state.current_step = step_index

    st.markdown("---")

    # Step 1: Define Task
    if current_step == steps[0]:
        st.subheader("Task Definition")

        col1, col2 = st.columns(2)

        with col1:
            task_name = st.text_input(
                "Training Task Name",
                value=st.session_state.training_draft.get("task_name", ""),
                placeholder="e.g., Finance_QA_FineTune_v1",
            )

            task_type = st.selectbox(
                "Task Type",
                [
                    "Question Answering",
                    "Text Generation",
                    "Summarization",
                    "Classification",
                    "Conversational AI",
                    "Code Generation",
                ],
                index=0,
            )

        with col2:
            priority = st.select_slider(
                "Training Priority",
                options=["Low", "Medium", "High", "Critical"],
                value="Medium",
            )

            budget = st.number_input(
                "Training Budget ($)",
                min_value=10.0,
                max_value=10000.0,
                value=500.0,
                step=50.0,
            )

        task_description = st.text_area(
            "Task Description",
            height=100,
            placeholder="Describe what you want the model to learn...",
        )

        # Save to session
        if task_name:
            st.session_state.training_draft["task_name"] = task_name
            st.session_state.training_draft["task_type"] = task_type
            st.session_state.training_draft["priority"] = priority
            st.session_state.training_draft["budget"] = budget
            st.session_state.training_draft["description"] = task_description

    # Step 2: Select Base Model
    elif current_step == steps[1]:
        st.subheader("Base Model Selection")

        base_models = pd.DataFrame(
            {
                "Model": [
                    "Claude 3 Sonnet",
                    "Titan Text Express",
                    "LLaMA 2 70B",
                    "GPT-4 Base",
                    "Jurassic-2 Mid",
                    "Command R+",
                ],
                "Cost per 1K tokens": [
                    "$0.015",
                    "$0.012",
                    "$0.008",
                    "$0.030",
                    "$0.010",
                    "$0.009",
                ],
                "Max Context": ["200K", "128K", "32K", "128K", "256K", "128K"],
                "Recommended For": [
                    "Enterprise QA",
                    "General Text",
                    "Research",
                    "Complex Tasks",
                    "Long Documents",
                    "RAG Systems",
                ],
            }
        )

        selected_base = st.selectbox(
            "Select Base Model", base_models["Model"].tolist(), index=0
        )

        # Display model details
        if selected_base:
            model_details = base_models[base_models["Model"] == selected_base].iloc[0]

            col1, col2 = st.columns(2)
            with col1:
                st.info(f"**Cost:** {model_details['Cost per 1K tokens']}")
                st.info(f"**Context:** {model_details['Max Context']}")

            with col2:
                st.info(f"**Best for:** {model_details['Recommended For']}")
                st.checkbox(f"Use {selected_base} as base model", value=True)

        st.session_state.training_draft["base_model"] = selected_base

    # Step 3: Configure Training Data
    elif current_step == steps[2]:
        st.subheader("Training Data Configuration")

        # Dataset selection
        available_datasets = [
            "Finance_QA_v1",
            "HR_Policies",
            "Support_FAQ",
            "Legal_Docs",
            "Technical_Manual",
            "Company_Wiki",
        ]

        selected_datasets = st.multiselect(
            "Select Training Datasets",
            available_datasets,
            default=available_datasets[:2],
        )

        # Data split configuration
        st.markdown("**Train/Validation/Test Split**")

        split_col1, split_col2, split_col3 = st.columns(3)

        with split_col1:
            train_split = st.slider("Training %", 50, 90, 70)

        with split_col2:
            val_split = st.slider("Validation %", 5, 30, 15)

        with split_col3:
            test_split = 100 - train_split - val_split
            st.metric("Test %", test_split)

        # Data preprocessing options
        with st.expander("Advanced Data Settings"):
            st.checkbox("Remove duplicates", value=True)
            st.checkbox("Balance classes", value=False)
            st.checkbox("Augment training data", value=False)

            augmentation_factor = st.slider(
                "Augmentation factor", 1.0, 3.0, 1.5, 0.1, disabled=True
            )

        st.session_state.training_draft["datasets"] = selected_datasets
        st.session_state.training_draft["train_split"] = train_split
        st.session_state.training_draft["val_split"] = val_split
        st.session_state.training_draft["test_split"] = test_split

    # Step 4: Hyperparameters
    elif current_step == steps[3]:
        st.subheader("Hyperparameter Configuration")

        col1, col2 = st.columns(2)

        with col1:
            learning_rate = st.select_slider(
                "Learning Rate",
                options=["1e-6", "5e-6", "1e-5", "5e-5", "1e-4", "5e-4"],
                value="1e-5",
            )

            batch_size = st.select_slider(
                "Batch Size", options=[4, 8, 16, 32, 64, 128], value=32
            )

            epochs = st.slider("Epochs", 1, 50, 10)

        with col2:
            warmup_steps = st.number_input("Warmup Steps", 0, 5000, 500)

            weight_decay = st.select_slider(
                "Weight Decay",
                options=["0", "1e-6", "1e-5", "1e-4", "1e-3", "1e-2"],
                value="1e-4",
            )

            max_grad_norm = st.slider("Max Gradient Norm", 0.1, 5.0, 1.0, 0.1)

        # Advanced settings
        with st.expander("Advanced Hyperparameters"):
            col_adv1, col_adv2 = st.columns(2)

            with col_adv1:
                optimizer = st.selectbox(
                    "Optimizer", ["AdamW", "Adam", "SGD", "Adafactor"]
                )
                scheduler = st.selectbox(
                    "Scheduler", ["Linear", "Cosine", "Constant", "Polynomial"]
                )

            with col_adv2:
                dropout = st.slider("Dropout Rate", 0.0, 0.5, 0.1, 0.05)
                seed = st.number_input("Random Seed", 0, 1000000, 42)

        st.session_state.training_draft["hyperparams"] = {
            "learning_rate": learning_rate,
            "batch_size": batch_size,
            "epochs": epochs,
            "warmup_steps": warmup_steps,
            "weight_decay": weight_decay,
            "max_grad_norm": max_grad_norm,
            "optimizer": optimizer,
            "scheduler": scheduler,
            "dropout": dropout,
            "seed": seed,
        }

    # Step 5: Evaluation Metrics
    elif current_step == steps[4]:
        st.subheader("Evaluation Configuration")

        # Metric selection
        metrics = st.multiselect(
            "Evaluation Metrics",
            [
                "Accuracy",
                "F1 Score",
                "Precision",
                "Recall",
                "ROUGE",
                "BLEU",
                "Perplexity",
                "Latency",
                "Cost per Inference",
            ],
            default=["Accuracy", "F1 Score", "Latency"],
        )

        # Evaluation dataset
        st.markdown("**Evaluation Dataset**")

        eval_option = st.radio(
            "Evaluation Source",
            [
                "Use test split from training data",
                "Upload custom evaluation dataset",
                "Use existing evaluation dataset",
            ],
        )

        if eval_option == "Upload custom evaluation dataset":
            eval_file = st.file_uploader(
                "Upload evaluation data", type=["csv", "json", "parquet"]
            )
            if eval_file:
                st.success(f"Uploaded: {eval_file.name}")

        # Success criteria
        st.markdown("**Success Criteria**")

        crit_col1, crit_col2 = st.columns(2)

        with crit_col1:
            min_accuracy = st.slider("Minimum Accuracy", 0.0, 1.0, 0.75, 0.05)

        with crit_col2:
            max_latency = st.slider("Maximum Latency (ms)", 100, 5000, 2000, 100)

        st.session_state.training_draft["evaluation"] = {
            "metrics": metrics,
            "eval_source": eval_option,
            "min_accuracy": min_accuracy,
            "max_latency": max_latency,
        }

    # Step 6: Review and Launch
    elif current_step == steps[5]:
        st.subheader("Review Training Configuration")

        # Display configuration summary
        st.json(st.session_state.training_draft)

        # Cost estimation
        st.markdown("### Estimated Cost & Resources")

        est_col1, est_col2, est_col3 = st.columns(3)

        with est_col1:
            st.metric("Estimated Cost", "$425-575")

        with est_col2:
            st.metric("Estimated Time", "3-5 hours")

        with est_col3:
            st.metric("GPU Hours", "45-60")

        # Launch options
        st.markdown("### Launch Training Run")

        launch_col1, launch_col2 = st.columns(2)

        with launch_col1:
            if st.button("🚀 Launch Now", type="primary", use_container_width=True):
                st.success("Training run initiated!")
                st.balloons()

                # Reset for next run
                st.session_state.training_draft = {}
                st.session_state.current_step = 0

        with launch_col2:
            schedule_time = st.date_input("Schedule for")
            schedule_toggle = st.checkbox("Schedule training run")

            if schedule_toggle and schedule_time:
                st.button("📅 Schedule Run", use_container_width=True)

    # Navigation buttons
    st.markdown("---")
    nav_col1, nav_col2, nav_col3 = st.columns([1, 2, 1])

    with nav_col1:
        if step_index > 0:
            if st.button("⬅️ Previous Step", use_container_width=True):
                st.session_state.current_step = step_index - 1
                st.rerun()

    with nav_col3:
        if step_index < len(steps) - 1:
            if st.button("Next Step ➡️", type="primary", use_container_width=True):
                st.session_state.current_step = step_index + 1
                st.rerun()
        else:
            if st.button("🔄 New Training Run", use_container_width=True):
                st.session_state.training_draft = {}
                st.session_state.current_step = 0
                st.rerun()

    # Active training runs
    st.markdown("---")
    st.subheader("Active Training Runs")

    active_runs = pd.DataFrame(
        {
            "Run ID": ["TR-2025-001", "TR-2025-002", "TR-2025-003"],
            "Model": ["LLaMA 2 Adapter", "Claude 3 FT", "Titan Text FT"],
            "Status": ["🟢 Running", "🟡 Queued", "🔵 Preparing"],
            "Progress": [65, 0, 10],
            "Started": ["2 hours ago", "30 min ago", "5 min ago"],
            "Estimated Completion": ["1 hour", "4 hours", "3 hours"],
        }
    )

    st.dataframe(active_runs, use_container_width=True)


# ==================== EXPERIMENTS PAGE MODULE ====================
def experiments_page():
    """Display experiments tracking and logs"""
    st.header("🧪 Experiments & Analytics")

    # Experiment filters
    filter_col1, filter_col2, filter_col3 = st.columns(3)

    with filter_col1:
        status_filter = st.multiselect(
            "Filter by Status",
            ["Completed", "Running", "Failed", "Queued", "Cancelled"],
            default=["Completed", "Running"],
        )

    with filter_col2:
        date_range = st.date_input(
            "Date Range", value=(datetime(2025, 1, 1), datetime(2025, 1, 8))
        )

    with filter_col3:
        model_filter = st.multiselect(
            "Filter by Model",
            ["Claude 3", "Titan Text", "LLaMA 2", "GPT-4", "Jurassic-2", "Command R+"],
            default=["Claude 3", "Titan Text", "LLaMA 2"],
        )

    # Experiments history
    st.subheader("Experiment History")

    experiments = pd.DataFrame(
        {
            "Experiment ID": [
                "EXP-2025-101",
                "EXP-2025-102",
                "EXP-2025-103",
                "EXP-2025-104",
            ],
            "Name": [
                "Finance QA Fine-tuning",
                "HR Policy Classifier",
                "Support Bot Training",
                "Legal Document Summarization",
            ],
            "Model": ["Claude 3", "LLaMA 2", "Titan Text", "GPT-4"],
            "Status": ["✅ Completed", "🟢 Running", "✅ Completed", "🔴 Failed"],
            "Accuracy": ["87%", "N/A", "92%", "N/A"],
            "Started": ["2025-01-05", "2025-01-07", "2025-01-03", "2025-01-01"],
            "Duration": ["12 hours", "18 hours (ongoing)", "8 hours", "6 hours"],
            "Cost": ["$245", "$180 (est.)", "$310", "$120"],
            "Actions": ["📊 View", "📊 View", "📊 View", "📊 View"],
        }
    )

    # Apply filters
    filtered_experiments = experiments[
        experiments["Status"].apply(
            lambda x: any(status in x for status in status_filter)
        )
        & experiments["Model"].isin(model_filter)
    ]

    # Display with interactive features
    edited_experiments = st.data_editor(
        filtered_experiments,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Actions": st.column_config.Column(width="small"),
            "Status": st.column_config.SelectboxColumn(
                options=[
                    "✅ Completed",
                    "🟢 Running",
                    "🟡 Queued",
                    "🔴 Failed",
                    "⚫ Cancelled",
                ]
            ),
        },
    )

    # Experiment details
    st.subheader("Experiment Details")

    selected_exp = st.selectbox(
        "Select experiment to view details",
        filtered_experiments["Experiment ID"].tolist(),
    )

    if selected_exp:
        exp_data = filtered_experiments[
            filtered_experiments["Experiment ID"] == selected_exp
        ].iloc[0]

        detail_col1, detail_col2 = st.columns(2)

        with detail_col1:
            st.markdown(f"**Experiment:** {exp_data['Name']}")
            st.markdown(f"**ID:** {exp_data['Experiment ID']}")
            st.markdown(f"**Model:** {exp_data['Model']}")
            st.markdown(f"**Status:** {exp_data['Status']}")

        with detail_col2:
            st.markdown(f"**Started:** {exp_data['Started']}")
            st.markdown(f"**Duration:** {exp_data['Duration']}")
            st.markdown(f"**Cost:** {exp_data['Cost']}")

            if exp_data["Accuracy"] != "N/A":
                st.markdown(f"**Accuracy:** {exp_data['Accuracy']}")

        # Log viewer
        st.subheader("Experiment Logs")

        log_viewer = st.selectbox(
            "Log Level", ["All", "Info", "Warnings", "Errors", "Metrics"]
        )

        # Sample log data
        log_data = """
        2025-01-07 10:30:15 INFO: Experiment EXP-2025-102 started
        2025-01-07 10:31:22 INFO: Loading base model: LLaMA 2 70B
        2025-01-07 10:32:45 INFO: Training data loaded: 12,450 examples
        2025-01-07 10:35:10 INFO: Beginning epoch 1/10
        2025-01-07 10:40:22 METRIC: Training loss: 2.345
        2025-01-07 10:45:33 METRIC: Validation accuracy: 0.723
        2025-01-07 10:50:15 WARNING: Gradient norm (1.8) close to threshold (2.0)
        2025-01-07 10:55:42 INFO: Checkpoint saved: checkpoint_epoch_1
        """

        st.text_area("Log Output", log_data, height=200)

        # Log actions
        log_col1, log_col2, log_col3 = st.columns(3)

        with log_col1:
            st.button("📥 Download Logs", use_container_width=True)

        with log_col2:
            st.button("📊 View Metrics", use_container_width=True)

        with log_col3:
            if exp_data["Status"] == "🟢 Running":
                if st.button(
                    "⏹️ Stop Experiment", type="secondary", use_container_width=True
                ):
                    st.warning(f"Stop command sent to {selected_exp}")

    # Experiment comparison
    st.markdown("---")
    st.subheader("Experiment Comparison")

    compare_exps = st.multiselect(
        "Select experiments to compare",
        filtered_experiments["Experiment ID"].tolist(),
        max_selections=3,
    )

    if len(compare_exps) >= 2:
        comparison_data = filtered_experiments[
            filtered_experiments["Experiment ID"].isin(compare_exps)
        ][["Experiment ID", "Model", "Accuracy", "Cost", "Duration"]]

        st.dataframe(comparison_data, use_container_width=True)

        # Visual comparison
        if st.checkbox("Show comparison chart"):
            # Create comparison chart
            chart_data = pd.DataFrame(
                {
                    "Experiment": compare_exps,
                    "Accuracy": [
                        float(exp_data["Accuracy"].strip("%"))
                        for exp_data in filtered_experiments[
                            filtered_experiments["Experiment ID"].isin(compare_exps)
                        ]["Accuracy"].tolist()
                    ],
                    "Cost": [
                        float(exp_data["Cost"].strip("$").strip(" (est.)"))
                        for exp_data in filtered_experiments[
                            filtered_experiments["Experiment ID"].isin(compare_exps)
                        ]["Cost"].tolist()
                    ],
                }
            )

            col_comp1, col_comp2 = st.columns(2)

            with col_comp1:
                st.bar_chart(chart_data.set_index("Experiment")["Accuracy"])

            with col_comp2:
                st.bar_chart(chart_data.set_index("Experiment")["Cost"])


# ==================== MAIN APPLICATION ====================
def main():
    """Main application entry point"""

    # Initialize session state
    init_session()

    # Check authentication
    if not st.session_state.authenticated:
        login_page()
        st.stop()

    # ===== LANDING PAGE =====
    st.title("🔐 Private LLM Training & Evaluation Platform")

    # Create tabs for navigation
    tabs = st.tabs(
        [
            "🏠 Home",
            "📁 Data Sets",
            "🧠 Models",
            "📊 Evaluations",
            "🚀 Training Runs",
            "🧪 Experiments",
        ]
    )

    # Tab content
    with tabs[0]:
        homepage()

    with tabs[1]:
        datasets_page()

    with tabs[2]:
        models_page()

    with tabs[3]:
        evaluations_page()

    with tabs[4]:
        training_runs_page()

    with tabs[5]:
        experiments_page()

    # Sidebar with user info
    with st.sidebar:
        st.markdown(f"### 👤 {st.session_state.user}")
        st.markdown("---")

        st.markdown("**Quick Navigation**")

        if st.button("🏠 Home Dashboard"):
            st.session_state.current_tab = 0
            st.rerun()

        if st.button("📤 Upload New Data"):
            st.session_state.current_tab = 1
            st.rerun()

        if st.button("🚀 New Training Run"):
            st.session_state.current_tab = 4
            st.rerun()

        st.markdown("---")

        # System status
        st.markdown("**System Status**")
        st.markdown("🟢 All systems operational")
        st.markdown("📈 24 active sessions")
        st.markdown("💾 1.2TB storage used")

        st.markdown("---")

        # Logout button
        if st.button("🚪 Logout", type="secondary"):
            st.session_state.clear()
            st.rerun()

        # Footer
        st.markdown("---")
        st.caption("LLM Ops Console v2.1")
        st.caption(f"© 2025 • {datetime.now().strftime('%Y-%m-%d %H:%M')}")


# ==================== APPLICATION ENTRY POINT ====================
if __name__ == "__main__":
    main()
