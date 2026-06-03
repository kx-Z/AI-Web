// 写作编辑器组件
import React, { useState } from 'react';
import './Writer.css';

const Writer = ({ onSubmit, isLoading, mode }) => {
  const [prompt, setPrompt] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!prompt.trim() || isLoading) return;
    
    onSubmit(prompt);
  };

  const handleClear = () => {
    setPrompt('');
  };

  return (
    <div className="writer-container">
      <form onSubmit={handleSubmit} className="writer-form">
        <div className="form-header">
          <h3>输入您的写作需求</h3>
          <span className="mode-badge">{mode}</span>
        </div>
        
        <textarea
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          placeholder="请描述您想要生成的内容...&#10;&#10;例如：&#10;- 写一篇关于人工智能发展的文章&#10;- 帮我写一封商务邮件，主题是项目合作&#10;- 创作一个科幻短篇故事"
          disabled={isLoading}
          rows={6}
          className="writer-input"
        />
        
        <div className="form-actions">
          <button
            type="button"
            onClick={handleClear}
            disabled={isLoading || !prompt}
            className="btn-clear"
          >
            清空
          </button>
          <button
            type="submit"
            disabled={isLoading || !prompt.trim()}
            className="btn-submit"
          >
            {isLoading ? (
              <>
                <span className="loading-spinner"></span>
                生成中...
              </>
            ) : (
              <>
                <span>✨</span>
                开始写作
              </>
            )}
          </button>
        </div>
      </form>
    </div>
  );
};

export default Writer;
