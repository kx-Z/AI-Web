// 主页面组件
import React, { useState, useCallback } from 'react';
import ModeSelector from '../components/ModeSelector';
import Writer from '../components/Writer';
import Output from '../components/Output';
import { generateContent } from '../services/api';
import './App.css';

function App() {
  const [selectedMode, setSelectedMode] = useState('article');
  const [content, setContent] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  // 处理写作提交
  const handleWrite = useCallback(async (prompt) => {
    setIsLoading(true);
    setError(null);
    setContent('');

    try {
      const response = await generateContent({
        prompt,
        mode: selectedMode,
        stream: false
      });

      if (response.success && response.content) {
        setContent(response.content);
      } else {
        throw new Error(response.error || '生成失败');
      }
    } catch (err) {
      console.error('生成错误:', err);
      setError(err.message || '生成内容时出错，请稍后重试');
    } finally {
      setIsLoading(false);
    }
  }, [selectedMode]);

  // 处理模式选择
  const handleSelectMode = useCallback((mode) => {
    setSelectedMode(mode);
    setContent('');
    setError(null);
  }, []);

  // 处理复制成功
  const handleCopySuccess = useCallback(() => {
    // 可以添加提示 toast
    console.log('内容已复制到剪贴板');
  }, []);

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <h1 className="app-title">
            <span className="title-icon">🤖</span>
            Qwen AI Writer
          </h1>
          <p className="app-subtitle">基于通义千问的智能写作助手</p>
        </div>
      </header>

      <main className="app-main">
        <div className="app-container">
          <div className="left-panel">
            <ModeSelector
              selectedMode={selectedMode}
              onSelectMode={handleSelectMode}
            />
            <Writer
              onSubmit={handleWrite}
              isLoading={isLoading}
              mode={selectedMode}
            />
          </div>

          <div className="right-panel">
            {error && (
              <div className="error-message">
                <span className="error-icon">⚠️</span>
                <span>{error}</span>
                <button
                  onClick={() => setError(null)}
                  className="btn-dismiss"
                >
                  ✕
                </button>
              </div>
            )}
            <Output
              content={content}
              isLoading={isLoading}
              mode={selectedMode}
              onCopy={handleCopySuccess}
            />
          </div>
        </div>
      </main>

      <footer className="app-footer">
        <p>Powered by Qwen | 通义千问大模型</p>
      </footer>
    </div>
  );
}

export default App;
