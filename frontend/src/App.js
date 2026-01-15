import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [question, setQuestion] = useState('');
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [recentSearches, setRecentSearches] = useState([]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!question.trim()) return;

    setLoading(true);
    setError(null);

    try {
      const result = await axios.post('http://localhost:8000/ask', {
        question: question,
        use_rag: true
      });
      setResponse(result.data);
      
      // Add to recent searches
      if (!recentSearches.includes(question)) {
        setRecentSearches([question, ...recentSearches.slice(0, 4)]);
      }
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to process your request. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleRecentSearch = (search) => {
    setQuestion(search);
  };

  return (
    <div className="app">
      {/* Header */}
      <header className="header">
        <div className="header-content">
          <div className="logo-section">
            <svg className="logo-icon" width="24" height="24" viewBox="0 0 24 24" fill="none">
              <path d="M9 3H5C3.89543 3 3 3.89543 3 5V9C3 10.1046 3.89543 11 5 11H9C10.1046 11 11 10.1046 11 9V5C11 3.89543 10.1046 3 9 3Z" fill="currentColor"/>
              <path d="M19 3H15C13.8954 3 13 3.89543 13 5V9C13 10.1046 13.8954 11 15 11H19C20.1046 11 21 10.1046 21 9V5C21 3.89543 20.1046 3 19 3Z" fill="currentColor"/>
              <path d="M9 13H5C3.89543 13 3 13.8954 3 15V19C3 20.1046 3.89543 21 5 21H9C10.1046 21 11 20.1046 11 19V15C11 13.8954 10.1046 13 9 13Z" fill="currentColor"/>
              <path d="M19 13H15C13.8954 13 13 13.8954 13 15V19C13 20.1046 13.8954 21 15 21H19C20.1046 21 21 20.1046 21 19V15C21 13.8954 20.1046 13 19 13Z" fill="currentColor"/>
            </svg>
            <div>
              <h1 className="header-title">Enterprise Knowledge Assistant</h1>
              <p className="header-subtitle">Search and get answers from company documents</p>
            </div>
          </div>
        </div>
      </header>

      <div className="main-layout">
        {/* Sidebar */}
        <aside className="sidebar">
          <div className="sidebar-section">
            <h3 className="sidebar-title">Recent Searches</h3>
            {recentSearches.length === 0 ? (
              <p className="sidebar-empty">No recent searches</p>
            ) : (
              <ul className="recent-list">
                {recentSearches.map((search, idx) => (
                  <li key={idx} className="recent-item" onClick={() => handleRecentSearch(search)}>
                    <svg className="recent-icon" width="16" height="16" viewBox="0 0 16 16" fill="none">
                      <path d="M8 2C4.68629 2 2 4.68629 2 8C2 11.3137 4.68629 14 8 14C11.3137 14 14 11.3137 14 8C14 4.68629 11.3137 2 8 2Z" stroke="currentColor" strokeWidth="1.5"/>
                      <path d="M8 5V8L10 10" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round"/>
                    </svg>
                    <span className="recent-text">{search}</span>
                  </li>
                ))}
              </ul>
            )}
          </div>

          <div className="sidebar-section">
            <h3 className="sidebar-title">Document Categories</h3>
            <ul className="category-list">
              <li className="category-item">
                <span className="category-dot"></span>
                HR Policies
              </li>
              <li className="category-item">
                <span className="category-dot"></span>
                Security & Compliance
              </li>
              <li className="category-item">
                <span className="category-dot"></span>
                Engineering Guidelines
              </li>
              <li className="category-item">
                <span className="category-dot"></span>
                Code of Conduct
              </li>
            </ul>
          </div>
        </aside>

        {/* Main Content */}
        <main className="main-content">
          {/* Search Section */}
          <div className="search-section">
            <form onSubmit={handleSubmit} className="search-form">
              <div className="search-input-wrapper">
                <svg className="search-icon" width="20" height="20" viewBox="0 0 20 20" fill="none">
                  <path d="M9 17C13.4183 17 17 13.4183 17 9C17 4.58172 13.4183 1 9 1C4.58172 1 1 4.58172 1 9C1 13.4183 4.58172 17 9 17Z" stroke="currentColor" strokeWidth="2"/>
                  <path d="M19 19L14.65 14.65" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
                </svg>
                <input
                  type="text"
                  value={question}
                  onChange={(e) => setQuestion(e.target.value)}
                  placeholder="Ask a question about company policies, documents, or procedures..."
                  className="search-input"
                  disabled={loading}
                />
              </div>
              <button type="submit" className="search-button" disabled={loading || !question.trim()}>
                {loading ? 'Searching...' : 'Search'}
              </button>
            </form>
          </div>

          {/* Error Message */}
          {error && (
            <div className="error-message">
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                <circle cx="8" cy="8" r="7" stroke="currentColor" strokeWidth="1.5"/>
                <path d="M8 4V8" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round"/>
                <circle cx="8" cy="11" r="0.5" fill="currentColor"/>
              </svg>
              {error}
            </div>
          )}

          {/* Results Section */}
          {response && (
            <div className="results-section">
              {/* Answer Panel */}
              <div className="answer-panel">
                <h2 className="panel-title">Answer</h2>
                <div className="answer-content">
                  {response.answer.split('\n').map((paragraph, idx) => (
                    paragraph.trim() && <p key={idx} className="answer-paragraph">{paragraph}</p>
                  ))}
                </div>
              </div>

              {/* Sources Panel */}
              {response.sources && response.sources.length > 0 && (
                <div className="sources-panel">
                  <h2 className="panel-title">Sources</h2>
                  <div className="sources-list">
                    {response.sources.map((source, idx) => (
                      <div key={idx} className="source-card">
                        <div className="source-header">
                          <svg className="source-icon" width="16" height="16" viewBox="0 0 16 16" fill="none">
                            <path d="M3 2C2.44772 2 2 2.44772 2 3V13C2 13.5523 2.44772 14 3 14H13C13.5523 14 14 13.5523 14 13V3C14 2.44772 13.5523 2 13 2H3Z" stroke="currentColor" strokeWidth="1.5"/>
                            <path d="M5 6H11" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round"/>
                            <path d="M5 9H11" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round"/>
                          </svg>
                          <span className="source-filename">{source.filename}</span>
                        </div>
                        <p className="source-preview">{source.text.substring(0, 200)}...</p>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          )}

          {/* Empty State */}
          {!response && !loading && !error && (
            <div className="empty-state">
              <svg className="empty-icon" width="64" height="64" viewBox="0 0 64 64" fill="none">
                <rect x="12" y="16" width="40" height="32" rx="2" stroke="currentColor" strokeWidth="2"/>
                <path d="M20 24H44" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
                <path d="M20 32H44" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
                <path d="M20 40H36" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
              </svg>
              <h3 className="empty-title">Search company knowledge</h3>
              <p className="empty-description">
                Ask questions about HR policies, security guidelines, procedures, and more.
                Get instant answers with references to source documents.
              </p>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}

export default App;
