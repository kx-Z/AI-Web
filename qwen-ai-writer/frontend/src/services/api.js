// API服务模块
import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';

// 创建axios实例
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 60000, // 60秒超时
  headers: {
    'Content-Type': 'application/json',
  },
});

// 请求拦截器
apiClient.interceptors.request.use(
  (config) => {
    // 可以在这里添加认证token等
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 响应拦截器
apiClient.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    console.error('API请求错误:', error);
    return Promise.reject(error);
  }
);

/**
 * 获取所有写作模式
 */
export const getWritingModes = async () => {
  const response = await apiClient.get('/api/writing/modes');
  return response;
};

/**
 * 生成写作内容（非流式）
 */
export const generateContent = async (data) => {
  const response = await apiClient.post('/api/writing/generate', data);
  return response;
};

/**
 * 生成写作内容（流式）
 * 返回EventSource对象
 */
export const generateContentStream = (data) => {
  const url = `${API_BASE_URL}/api/writing/generate/stream`;
  
  return new EventSource(url, {
    headers: {
      'Content-Type': 'application/json',
    },
  });
};

/**
 * 健康检查
 */
export const healthCheck = async () => {
  const response = await apiClient.get('/api/writing/health');
  return response;
};

export default apiClient;
