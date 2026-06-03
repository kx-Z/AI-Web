// 输出显示组件
import React, { useRef, useEffect } from 'react';
import './Output.css';

const Output = ({ content, isLoading, mode, onCopy }) => {
  const outputRef = useRef(null);

  // 自动滚动到底部
  useEffect(() => {
    if (outputRef.current) {
      outputRef.current.scrollTop = outputRef.current.scrollHeight;
    }
  }, [content]);

  const handleCopy = () => {
    if (content) {
      navigator.clipboard.writeText(content);
      onCopy && onCopy();
    }
  };

  if (!content && !isLoading) {
    return (
      <div className="output-container empty">
        <div className="empty-state">
          <div className="empty-icon">📝</div>
          <h3>等待生成内容</h3>
          <p>在左侧输入您的写作需求，AI将为您生成精彩内容</p>
        </div>
      </div>
    );
  }

  return (
    <div className="output-container">
      <div className="output-header">
        <div className="output-info">
          <h3>生成结果</h3>
          {mode && <span className="mode-label">模式：{mode}</span>}
        </div>
        <div className="output-actions">
          <button
            onClick={handleCopy}
            disabled={!content || isLoading}
            className="btn-copy"
            title="复制内容"
          >
            📋 复制
          </button>
        </div>
      </div>

      <div ref={outputRef} className="output-content">
        {isLoading && !content && (
          <div className="loading-state">
            <div className="loading-dots">
              <span></span>
              <span></span>
              <span></span>
            </div>
            <p>AI正在思考中...</p>
          </div>
        )}
        
        {content && (
          <div className="content-text">
            {content.split('\n').map((line, index) => (
              <p key={index} className={line.trim() ? '' : 'empty-line'}>
                {line}
              </p>
            ))}
          </div>
        )}

        {isLoading && content && (
          <div className="cursor-blink">▋</div>
        )}
      </div>
    </div>
  );
};

export default Output;
