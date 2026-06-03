// 模式选择组件
import React from 'react';
import './ModeSelector.css';

const MODES = [
  { id: 'article', name: '文章写作', icon: '📄', description: '撰写结构清晰的文章' },
  { id: 'email', name: '邮件写作', icon: '✉️', description: '专业商务邮件' },
  { id: 'creative', name: '创意写作', icon: '✨', description: '故事、诗歌等创意内容' },
  { id: 'report', name: '报告写作', icon: '📊', description: '专业分析报告' },
  { id: 'social_media', name: '社交媒体', icon: '📱', description: '吸引眼球的社交内容' },
  { id: 'code', name: '代码生成', icon: '💻', description: '高质量代码编写' },
];

const ModeSelector = ({ selectedMode, onSelectMode }) => {
  return (
    <div className="mode-selector">
      <h3 className="selector-title">选择写作模式</h3>
      <div className="mode-grid">
        {MODES.map((mode) => (
          <button
            key={mode.id}
            onClick={() => onSelectMode(mode.id)}
            className={`mode-card ${selectedMode === mode.id ? 'active' : ''}`}
          >
            <div className="mode-icon">{mode.icon}</div>
            <div className="mode-info">
              <h4 className="mode-name">{mode.name}</h4>
              <p className="mode-description">{mode.description}</p>
            </div>
          </button>
        ))}
      </div>
    </div>
  );
};

export default ModeSelector;
