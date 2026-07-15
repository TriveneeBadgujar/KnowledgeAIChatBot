def get_premium_css(dark_mode=False):
    if dark_mode:
        return """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

        :root {
            --primary: #2563EB;
            --primary-light: #3B82F6;
            --primary-dark: #1D4ED8;
            --accent: #4F46E5;
            --success: #10B981;
            --warning: #F59E0B;
            --danger: #EF4444;
            --bg-primary: #0F172A;
            --bg-secondary: #1E293B;
            --bg-tertiary: #334155;
            --bg-card: #1E293B;
            --bg-card-hover: #2D3A4F;
            --text-primary: #F1F5F9;
            --text-secondary: #94A3B8;
            --text-muted: #64748B;
            --border: #334155;
            --border-light: #475569;
            --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
            --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.4);
            --glass-bg: rgba(30, 41, 59, 0.8);
            --glass-border: rgba(148, 163, 184, 0.1);
        }

        .stApp {
            background: linear-gradient(135deg, #0F172A 0%, #1E293B 50%, #0F172A 100%) !important;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
            color: var(--text-primary) !important;
        }

        .stApp > header {
            background: transparent !important;
        }

        .block-container {
            padding-top: 1rem !important;
            max-width: 100% !important;
        }

        .main .block-container {
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }

        /* Sidebar Styling */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0F172A 0%, #1E293B 100%) !important;
            border-right: 1px solid var(--border) !important;
        }

        section[data-testid="stSidebar"] .stMarkdown {
            color: var(--text-primary) !important;
        }

        section[data-testid="stSidebar"] .stMarkdown h1,
        section[data-testid="stSidebar"] .stMarkdown h2,
        section[data-testid="stSidebar"] .stMarkdown h3 {
            color: var(--text-primary) !important;
        }

        /* Logo Container */
        .logo-container {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            border-radius: 16px;
            padding: 20px;
            margin-bottom: 24px;
            box-shadow: 0 8px 32px rgba(37, 99, 235, 0.3);
        }

        .logo-container h1 {
            color: white !important;
            font-size: 1.5rem !important;
            font-weight: 800 !important;
            margin: 0 !important;
            letter-spacing: -0.02em;
        }

        .logo-container p {
            color: rgba(255, 255, 255, 0.8) !important;
            font-size: 0.85rem !important;
            margin: 4px 0 0 0 !important;
        }

        /* Navigation Items */
        .nav-item {
            display: flex;
            align-items: center;
            padding: 12px 16px;
            border-radius: 12px;
            margin-bottom: 4px;
            cursor: pointer;
            transition: all 0.2s ease;
            background: transparent;
            border: none;
            width: 100%;
            text-align: left;
            color: var(--text-secondary);
        }

        .nav-item:hover {
            background: var(--bg-tertiary);
            color: var(--text-primary);
        }

        .nav-item.active {
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.2) 0%, rgba(79, 70, 229, 0.2) 100%);
            color: var(--primary-light);
        }

        .nav-icon {
            width: 20px;
            height: 20px;
            margin-right: 12px;
            opacity: 0.8;
        }

        /* Section Headers */
        .section-header {
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--text-muted);
            padding: 8px 16px;
            margin-top: 16px;
        }

        /* Cards */
        .premium-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 16px;
            transition: all 0.3s ease;
            box-shadow: var(--shadow);
        }

        .premium-card:hover {
            border-color: var(--primary);
            box-shadow: var(--shadow-lg), 0 0 0 1px rgba(37, 99, 235, 0.1);
            transform: translateY(-2px);
        }

        /* Upload Area */
        .upload-area {
            border: 2px dashed var(--border);
            border-radius: 20px;
            padding: 48px;
            text-align: center;
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.05) 0%, rgba(79, 70, 229, 0.05) 100%);
            transition: all 0.3s ease;
            cursor: pointer;
        }

        .upload-area:hover {
            border-color: var(--primary);
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.1) 0%, rgba(79, 70, 229, 0.1) 100%);
            transform: scale(1.01);
        }

        .upload-icon {
            font-size: 4rem;
            margin-bottom: 16px;
            display: block;
        }

        /* Welcome Section */
        .welcome-section {
            text-align: center;
            padding: 48px 24px;
        }

        .welcome-title {
            font-size: 2.5rem !important;
            font-weight: 800 !important;
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 16px !important;
            letter-spacing: -0.03em;
        }

        .welcome-subtitle {
            font-size: 1.1rem !important;
            color: var(--text-secondary) !important;
            max-width: 600px;
            margin: 0 auto 32px auto !important;
            line-height: 1.6;
        }

        /* Suggestion Cards */
        .suggestion-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 12px;
            margin-top: 32px;
        }

        .suggestion-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 16px;
            text-align: left;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .suggestion-card:hover {
            border-color: var(--primary);
            background: var(--bg-card-hover);
            transform: translateY(-2px);
        }

        .suggestion-icon {
            font-size: 1.5rem;
            margin-bottom: 8px;
        }

        .suggestion-text {
            font-size: 0.9rem;
            color: var(--text-primary);
            font-weight: 500;
        }

        /* Chat Messages */
        .chat-message {
            padding: 20px;
            border-radius: 16px;
            margin-bottom: 16px;
            animation: fadeIn 0.3s ease;
        }

        .user-message {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            color: white;
            margin-left: 60px;
            border-bottom-right-radius: 4px;
        }

        .assistant-message {
            background: var(--bg-card);
            border: 1px solid var(--border);
            margin-right: 60px;
            border-bottom-left-radius: 4px;
        }

        .message-header {
            display: flex;
            align-items: center;
            margin-bottom: 12px;
        }

        .message-avatar {
            width: 32px;
            height: 32px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.9rem;
            margin-right: 12px;
        }

        .user-avatar {
            background: rgba(255, 255, 255, 0.2);
        }

        .assistant-avatar {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
        }

        .message-name {
            font-weight: 600;
            font-size: 0.9rem;
        }

        .message-time {
            font-size: 0.75rem;
            color: var(--text-muted);
            margin-left: auto;
        }

        .message-content {
            line-height: 1.7;
            font-size: 0.95rem;
        }

        /* Source References */
        .source-card {
            background: var(--bg-tertiary);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 12px 16px;
            margin-top: 12px;
            display: flex;
            align-items: center;
            gap: 12px;
            transition: all 0.2s ease;
        }

        .source-card:hover {
            border-color: var(--primary);
            background: var(--bg-card-hover);
        }

        .source-icon {
            width: 40px;
            height: 40px;
            border-radius: 10px;
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.2) 0%, rgba(79, 70, 229, 0.2) 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.2rem;
        }

        .source-info {
            flex: 1;
        }

        .source-name {
            font-weight: 600;
            font-size: 0.9rem;
            color: var(--text-primary);
        }

        .source-meta {
            font-size: 0.8rem;
            color: var(--text-muted);
        }

        .confidence-badge {
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
        }

        .confidence-high {
            background: rgba(16, 185, 129, 0.2);
            color: var(--success);
        }

        .confidence-medium {
            background: rgba(245, 158, 11, 0.2);
            color: var(--warning);
        }

        .confidence-low {
            background: rgba(239, 68, 68, 0.2);
            color: var(--danger);
        }

        /* Action Buttons */
        .action-buttons {
            display: flex;
            gap: 8px;
            margin-top: 12px;
        }

        .action-btn {
            padding: 8px 12px;
            border-radius: 8px;
            border: 1px solid var(--border);
            background: var(--bg-tertiary);
            color: var(--text-secondary);
            font-size: 0.8rem;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .action-btn:hover {
            border-color: var(--primary);
            color: var(--primary-light);
            background: rgba(37, 99, 235, 0.1);
        }

        /* Right Panel */
        .context-panel {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 20px;
            height: fit-content;
            position: sticky;
            top: 20px;
        }

        .context-panel-title {
            font-size: 1rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 16px;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .chunk-card {
            background: var(--bg-tertiary);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 16px;
            margin-bottom: 12px;
            transition: all 0.2s ease;
        }

        .chunk-card:hover {
            border-color: var(--primary);
        }

        .chunk-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 8px;
        }

        .chunk-doc {
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--primary-light);
        }

        .chunk-score {
            font-size: 0.75rem;
            padding: 2px 8px;
            border-radius: 12px;
            background: rgba(16, 185, 129, 0.2);
            color: var(--success);
        }

        .chunk-text {
            font-size: 0.85rem;
            color: var(--text-secondary);
            line-height: 1.5;
        }

        .chunk-page {
            font-size: 0.75rem;
            color: var(--text-muted);
            margin-top: 8px;
        }

        /* Buttons */
        .stButton > button {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%) !important;
            color: white !important;
            border: none !important;
            border-radius: 12px !important;
            padding: 12px 24px !important;
            font-weight: 600 !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3) !important;
        }

        .stButton > button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(37, 99, 235, 0.4) !important;
        }

        .stButton > button:active {
            transform: translateY(0) !important;
        }

        /* Input Styling */
        .stTextArea > div > div > textarea {
            background: var(--bg-card) !important;
            border: 2px solid var(--border) !important;
            border-radius: 16px !important;
            color: var(--text-primary) !important;
            padding: 16px !important;
            font-size: 1rem !important;
            transition: all 0.3s ease !important;
        }

        .stTextArea > div > div > textarea:focus {
            border-color: var(--primary) !important;
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.1) !important;
        }

        .stTextInput > div > div > input {
            background: var(--bg-card) !important;
            border: 2px solid var(--border) !important;
            border-radius: 12px !important;
            color: var(--text-primary) !important;
            padding: 12px 16px !important;
        }

        .stTextInput > div > div > input:focus {
            border-color: var(--primary) !important;
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.1) !important;
        }

        /* File Uploader */
        .stFileUploader {
            background: var(--bg-card);
            border: 2px dashed var(--border);
            border-radius: 16px;
            padding: 24px;
            transition: all 0.3s ease;
        }

        .stFileUploader:hover {
            border-color: var(--primary);
        }

        /* Progress Bar */
        .stProgress > div > div > div {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%) !important;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            background: var(--bg-secondary);
            border-radius: 12px;
            padding: 4px;
            gap: 4px;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 10px;
            padding: 10px 20px;
            color: var(--text-secondary);
            font-weight: 500;
        }

        .stTabs [aria-selected="true"] {
            background: var(--primary);
            color: white;
        }

        /* Expander */
        .streamlit-expanderHeader {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 12px 16px;
            font-weight: 600;
        }

        /* Dividers */
        hr {
            border-color: var(--border) !important;
        }

        /* Animations */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes slideIn {
            from { opacity: 0; transform: translateX(-20px); }
            to { opacity: 1; transform: translateX(0); }
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }

        @keyframes spin {
            from { transform: rotate(0deg); }
            to { transform: rotate(360deg); }
        }

        .animate-fade-in {
            animation: fadeIn 0.5s ease;
        }

        .animate-slide-in {
            animation: slideIn 0.3s ease;
        }

        .animate-pulse {
            animation: pulse 2s infinite;
        }

        /* Thinking Indicator */
        .thinking-indicator {
            display: flex;
            align-items: center;
            gap: 8px;
            padding: 12px 16px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            margin: 16px 0;
        }

        .thinking-dots {
            display: flex;
            gap: 4px;
        }

        .thinking-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: var(--primary);
            animation: pulse 1.5s infinite;
        }

        .thinking-dot:nth-child(2) { animation-delay: 0.3s; }
        .thinking-dot:nth-child(3) { animation-delay: 0.6s; }

        /* Metric Cards */
        .metric-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 16px;
            text-align: center;
        }

        .metric-value {
            font-size: 1.5rem;
            font-weight: 700;
            color: var(--primary-light);
        }

        .metric-label {
            font-size: 0.8rem;
            color: var(--text-muted);
            margin-top: 4px;
        }

        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }

        ::-webkit-scrollbar-track {
            background: var(--bg-secondary);
        }

        ::-webkit-scrollbar-thumb {
            background: var(--border);
            border-radius: 4px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: var(--border-light);
        }

        /* Document Library */
        .doc-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 16px;
            display: flex;
            align-items: center;
            gap: 16px;
            transition: all 0.2s ease;
            margin-bottom: 8px;
        }

        .doc-card:hover {
            border-color: var(--primary);
            background: var(--bg-card-hover);
            transform: translateX(4px);
        }

        .doc-icon {
            width: 48px;
            height: 48px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
        }

        .doc-icon.pdf { background: rgba(239, 68, 68, 0.2); }
        .doc-icon.docx { background: rgba(37, 99, 235, 0.2); }
        .doc-icon.txt { background: rgba(107, 114, 128, 0.2); }
        .doc-icon.csv { background: rgba(16, 185, 129, 0.2); }
        .doc-icon.md { background: rgba(139, 92, 246, 0.2); }

        .doc-info { flex: 1; }

        .doc-name {
            font-weight: 600;
            color: var(--text-primary);
            margin-bottom: 4px;
        }

        .doc-meta {
            font-size: 0.8rem;
            color: var(--text-muted);
        }

        .doc-actions {
            display: flex;
            gap: 8px;
        }

        /* Status Badges */
        .status-badge {
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
        }

        .status-ready {
            background: rgba(16, 185, 129, 0.2);
            color: var(--success);
        }

        .status-processing {
            background: rgba(245, 158, 11, 0.2);
            color: var(--warning);
        }

        .status-error {
            background: rgba(239, 68, 68, 0.2);
            color: var(--danger);
        }

        /* Toast Notifications */
        .toast {
            position: fixed;
            bottom: 24px;
            right: 24px;
            padding: 16px 24px;
            border-radius: 12px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            box-shadow: var(--shadow-lg);
            animation: slideIn 0.3s ease;
            z-index: 1000;
        }

        /* Search Results */
        .search-result {
            padding: 16px;
            border-radius: 12px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            margin-bottom: 12px;
            transition: all 0.2s ease;
        }

        .search-result:hover {
            border-color: var(--primary);
        }

        .search-highlight {
            background: rgba(37, 99, 235, 0.2);
            padding: 2px 4px;
            border-radius: 4px;
        }

        /* Storage Indicator */
        .storage-bar {
            height: 8px;
            background: var(--bg-tertiary);
            border-radius: 4px;
            overflow: hidden;
            margin-top: 8px;
        }

        .storage-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--primary) 0%, var(--accent) 100%);
            border-radius: 4px;
            transition: width 0.3s ease;
        }

        /* Responsive */
        @media (max-width: 768px) {
            .welcome-title {
                font-size: 1.8rem !important;
            }
            .suggestion-grid {
                grid-template-columns: 1fr 1fr;
            }
            .user-message, .assistant-message {
                margin-left: 0;
                margin-right: 0;
            }
        }
        </style>
        """

    else:
        return """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

        :root {
            --primary: #2563EB;
            --primary-light: #3B82F6;
            --primary-dark: #1D4ED8;
            --accent: #4F46E5;
            --success: #10B981;
            --warning: #F59E0B;
            --danger: #EF4444;
            --bg-primary: #F8FAFC;
            --bg-secondary: #F1F5F9;
            --bg-tertiary: #E2E8F0;
            --bg-card: #FFFFFF;
            --bg-card-hover: #F8FAFC;
            --text-primary: #0F172A;
            --text-secondary: #475569;
            --text-muted: #94A3B8;
            --border: #E2E8F0;
            --border-light: #CBD5E1;
            --shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
            --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
            --glass-bg: rgba(255, 255, 255, 0.8);
            --glass-border: rgba(0, 0, 0, 0.05);
        }

        .stApp {
            background: var(--bg-primary) !important;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
            color: var(--text-primary) !important;
        }

        .stApp > header {
            background: transparent !important;
        }

        .block-container {
            padding-top: 1rem !important;
            max-width: 100% !important;
        }

        .main .block-container {
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }

        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%) !important;
            border-right: 1px solid var(--border) !important;
        }

        section[data-testid="stSidebar"] .stMarkdown {
            color: var(--text-primary) !important;
        }

        .logo-container {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            border-radius: 16px;
            padding: 20px;
            margin-bottom: 24px;
            box-shadow: 0 8px 32px rgba(37, 99, 235, 0.3);
        }

        .logo-container h1 {
            color: white !important;
            font-size: 1.5rem !important;
            font-weight: 800 !important;
            margin: 0 !important;
            letter-spacing: -0.02em;
        }

        .logo-container p {
            color: rgba(255, 255, 255, 0.85) !important;
            font-size: 0.85rem !important;
            margin: 4px 0 0 0 !important;
        }

        .nav-item {
            display: flex;
            align-items: center;
            padding: 12px 16px;
            border-radius: 12px;
            margin-bottom: 4px;
            cursor: pointer;
            transition: all 0.2s ease;
            background: transparent;
            border: none;
            width: 100%;
            text-align: left;
            color: var(--text-secondary);
        }

        .nav-item:hover {
            background: var(--bg-secondary);
            color: var(--text-primary);
        }

        .nav-item.active {
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.1) 0%, rgba(79, 70, 229, 0.1) 100%);
            color: var(--primary);
        }

        .section-header {
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--text-muted);
            padding: 8px 16px;
            margin-top: 16px;
        }

        .premium-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 16px;
            transition: all 0.3s ease;
            box-shadow: var(--shadow);
        }

        .premium-card:hover {
            border-color: var(--primary);
            box-shadow: var(--shadow-lg);
            transform: translateY(-2px);
        }

        .upload-area {
            border: 2px dashed var(--border);
            border-radius: 20px;
            padding: 48px;
            text-align: center;
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.03) 0%, rgba(79, 70, 229, 0.03) 100%);
            transition: all 0.3s ease;
            cursor: pointer;
        }

        .upload-area:hover {
            border-color: var(--primary);
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.08) 0%, rgba(79, 70, 229, 0.08) 100%);
            transform: scale(1.01);
        }

        .upload-icon {
            font-size: 4rem;
            margin-bottom: 16px;
            display: block;
        }

        .welcome-section {
            text-align: center;
            padding: 48px 24px;
        }

        .welcome-title {
            font-size: 2.5rem !important;
            font-weight: 800 !important;
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 16px !important;
            letter-spacing: -0.03em;
        }

        .welcome-subtitle {
            font-size: 1.1rem !important;
            color: var(--text-secondary) !important;
            max-width: 600px;
            margin: 0 auto 32px auto !important;
            line-height: 1.6;
        }

        .suggestion-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 12px;
            margin-top: 32px;
        }

        .suggestion-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 16px;
            text-align: left;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .suggestion-card:hover {
            border-color: var(--primary);
            background: var(--bg-card-hover);
            transform: translateY(-2px);
            box-shadow: var(--shadow-lg);
        }

        .suggestion-icon {
            font-size: 1.5rem;
            margin-bottom: 8px;
        }

        .suggestion-text {
            font-size: 0.9rem;
            color: var(--text-primary);
            font-weight: 500;
        }

        .chat-message {
            padding: 20px;
            border-radius: 16px;
            margin-bottom: 16px;
            animation: fadeIn 0.3s ease;
        }

        .user-message {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            color: white;
            margin-left: 60px;
            border-bottom-right-radius: 4px;
        }

        .assistant-message {
            background: var(--bg-card);
            border: 1px solid var(--border);
            margin-right: 60px;
            border-bottom-left-radius: 4px;
            box-shadow: var(--shadow);
        }

        .message-header {
            display: flex;
            align-items: center;
            margin-bottom: 12px;
        }

        .message-avatar {
            width: 32px;
            height: 32px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.9rem;
            margin-right: 12px;
        }

        .user-avatar {
            background: rgba(255, 255, 255, 0.2);
        }

        .assistant-avatar {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
        }

        .message-name {
            font-weight: 600;
            font-size: 0.9rem;
        }

        .message-time {
            font-size: 0.75rem;
            color: var(--text-muted);
            margin-left: auto;
        }

        .message-content {
            line-height: 1.7;
            font-size: 0.95rem;
        }

        .source-card {
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 12px 16px;
            margin-top: 12px;
            display: flex;
            align-items: center;
            gap: 12px;
            transition: all 0.2s ease;
        }

        .source-card:hover {
            border-color: var(--primary);
            background: var(--bg-card);
        }

        .source-icon {
            width: 40px;
            height: 40px;
            border-radius: 10px;
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.15) 0%, rgba(79, 70, 229, 0.15) 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.2rem;
        }

        .source-info {
            flex: 1;
        }

        .source-name {
            font-weight: 600;
            font-size: 0.9rem;
            color: var(--text-primary);
        }

        .source-meta {
            font-size: 0.8rem;
            color: var(--text-muted);
        }

        .confidence-badge {
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
        }

        .confidence-high {
            background: rgba(16, 185, 129, 0.15);
            color: var(--success);
        }

        .confidence-medium {
            background: rgba(245, 158, 11, 0.15);
            color: var(--warning);
        }

        .confidence-low {
            background: rgba(239, 68, 68, 0.15);
            color: var(--danger);
        }

        .action-buttons {
            display: flex;
            gap: 8px;
            margin-top: 12px;
        }

        .action-btn {
            padding: 8px 12px;
            border-radius: 8px;
            border: 1px solid var(--border);
            background: var(--bg-card);
            color: var(--text-secondary);
            font-size: 0.8rem;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .action-btn:hover {
            border-color: var(--primary);
            color: var(--primary);
            background: rgba(37, 99, 235, 0.05);
        }

        .context-panel {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 20px;
            height: fit-content;
            position: sticky;
            top: 20px;
            box-shadow: var(--shadow);
        }

        .context-panel-title {
            font-size: 1rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 16px;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .chunk-card {
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 16px;
            margin-bottom: 12px;
            transition: all 0.2s ease;
        }

        .chunk-card:hover {
            border-color: var(--primary);
        }

        .chunk-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 8px;
        }

        .chunk-doc {
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--primary);
        }

        .chunk-score {
            font-size: 0.75rem;
            padding: 2px 8px;
            border-radius: 12px;
            background: rgba(16, 185, 129, 0.15);
            color: var(--success);
        }

        .chunk-text {
            font-size: 0.85rem;
            color: var(--text-secondary);
            line-height: 1.5;
        }

        .chunk-page {
            font-size: 0.75rem;
            color: var(--text-muted);
            margin-top: 8px;
        }

        .stButton > button {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%) !important;
            color: white !important;
            border: none !important;
            border-radius: 12px !important;
            padding: 12px 24px !important;
            font-weight: 600 !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25) !important;
        }

        .stButton > button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(37, 99, 235, 0.35) !important;
        }

        .stTextArea > div > div > textarea {
            background: var(--bg-card) !important;
            border: 2px solid var(--border) !important;
            border-radius: 16px !important;
            color: var(--text-primary) !important;
            padding: 16px !important;
            font-size: 1rem !important;
            transition: all 0.3s ease !important;
        }

        .stTextArea > div > div > textarea:focus {
            border-color: var(--primary) !important;
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.1) !important;
        }

        .stTextInput > div > div > input {
            background: var(--bg-card) !important;
            border: 2px solid var(--border) !important;
            border-radius: 12px !important;
            color: var(--text-primary) !important;
            padding: 12px 16px !important;
        }

        .stTextInput > div > div > input:focus {
            border-color: var(--primary) !important;
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.1) !important;
        }

        .stFileUploader {
            background: var(--bg-card);
            border: 2px dashed var(--border);
            border-radius: 16px;
            padding: 24px;
            transition: all 0.3s ease;
        }

        .stFileUploader:hover {
            border-color: var(--primary);
        }

        .stProgress > div > div > div {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%) !important;
        }

        .stTabs [data-baseweb="tab-list"] {
            background: var(--bg-secondary);
            border-radius: 12px;
            padding: 4px;
            gap: 4px;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 10px;
            padding: 10px 20px;
            color: var(--text-secondary);
            font-weight: 500;
        }

        .stTabs [aria-selected="true"] {
            background: var(--primary);
            color: white;
        }

        .streamlit-expanderHeader {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 12px 16px;
            font-weight: 600;
        }

        hr {
            border-color: var(--border) !important;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes slideIn {
            from { opacity: 0; transform: translateX(-20px); }
            to { opacity: 1; transform: translateX(0); }
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }

        .animate-fade-in {
            animation: fadeIn 0.5s ease;
        }

        .animate-slide-in {
            animation: slideIn 0.3s ease;
        }

        .thinking-indicator {
            display: flex;
            align-items: center;
            gap: 8px;
            padding: 12px 16px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            margin: 16px 0;
            box-shadow: var(--shadow);
        }

        .thinking-dots {
            display: flex;
            gap: 4px;
        }

        .thinking-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: var(--primary);
            animation: pulse 1.5s infinite;
        }

        .thinking-dot:nth-child(2) { animation-delay: 0.3s; }
        .thinking-dot:nth-child(3) { animation-delay: 0.6s; }

        .metric-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 16px;
            text-align: center;
            box-shadow: var(--shadow);
        }

        .metric-value {
            font-size: 1.5rem;
            font-weight: 700;
            color: var(--primary);
        }

        .metric-label {
            font-size: 0.8rem;
            color: var(--text-muted);
            margin-top: 4px;
        }

        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }

        ::-webkit-scrollbar-track {
            background: var(--bg-secondary);
        }

        ::-webkit-scrollbar-thumb {
            background: var(--border);
            border-radius: 4px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: var(--border-light);
        }

        .doc-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 16px;
            display: flex;
            align-items: center;
            gap: 16px;
            transition: all 0.2s ease;
            margin-bottom: 8px;
        }

        .doc-card:hover {
            border-color: var(--primary);
            background: var(--bg-card-hover);
            transform: translateX(4px);
        }

        .doc-icon {
            width: 48px;
            height: 48px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
        }

        .doc-icon.pdf { background: rgba(239, 68, 68, 0.15); }
        .doc-icon.docx { background: rgba(37, 99, 235, 0.15); }
        .doc-icon.txt { background: rgba(107, 114, 128, 0.15); }
        .doc-icon.csv { background: rgba(16, 185, 129, 0.15); }
        .doc-icon.md { background: rgba(139, 92, 246, 0.15); }

        .doc-info { flex: 1; }

        .doc-name {
            font-weight: 600;
            color: var(--text-primary);
            margin-bottom: 4px;
        }

        .doc-meta {
            font-size: 0.8rem;
            color: var(--text-muted);
        }

        .status-badge {
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
        }

        .status-ready {
            background: rgba(16, 185, 129, 0.15);
            color: var(--success);
        }

        .status-processing {
            background: rgba(245, 158, 11, 0.15);
            color: var(--warning);
        }

        .storage-bar {
            height: 8px;
            background: var(--bg-tertiary);
            border-radius: 4px;
            overflow: hidden;
            margin-top: 8px;
        }

        .storage-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--primary) 0%, var(--accent) 100%);
            border-radius: 4px;
            transition: width 0.3s ease;
        }

        @media (max-width: 768px) {
            .welcome-title {
                font-size: 1.8rem !important;
            }
            .suggestion-grid {
                grid-template-columns: 1fr 1fr;
            }
            .user-message, .assistant-message {
                margin-left: 0;
                margin-right: 0;
            }
        }
        </style>
        """