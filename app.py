
import React, { useState, useEffect } from 'react';
import Home from './components/Home';
import Contact from './components/Contact';
import Admin from './components/Admin';
import { ViewState, Inquiry } from './types';

const App: React.FC = () => {
  const [currentView, setCurrentView] = useState<ViewState>('home');
  const [inquiries, setInquiries] = useState<Inquiry[]>([]);

  // データの読み込み (LocalStorageを簡易データベースとして使用)
  useEffect(() => {
    const saved = localStorage.getItem('inquiries');
    if (saved) {
      setInquiries(JSON.parse(saved));
    }

    // カスタムイベントによるナビゲーション制御
    const handleNav = () => setCurrentView('contact');
    window.addEventListener('nav-contact', handleNav);
    return () => window.removeEventListener('nav-contact', handleNav);
  }, []);

  // データの保存
  const saveInquiries = (updated: Inquiry[]) => {
    setInquiries(updated);
    localStorage.setItem('inquiries', JSON.stringify(updated));
  };

  const handleInquirySubmitted = (newInquiry: Inquiry) => {
    saveInquiries([newInquiry, ...inquiries]);
  };

  const handleUpdateInquiry = (updatedInquiry: Inquiry) => {
    const next = inquiries.map(iq => iq.id === updatedInquiry.id ? updatedInquiry : iq);
    saveInquiries(next);
  };

  return (
    <div className="min-h-screen flex flex-col font-sans bg-slate-50">
      {/* ヘッダーナビゲーション */}
      <header className="sticky top-0 z-50 bg-white/80 backdrop-blur-md shadow-sm border-b border-slate-200">
        <div className="max-w-7xl mx-auto px-4 h-16 flex items-center justify-between">
          <div 
            className="flex items-center gap-2 cursor-pointer group"
            onClick={() => setCurrentView('home')}
          >
            <div className="w-9 h-9 bg-blue-600 rounded-xl flex items-center justify-center text-white shadow-blue-200 shadow-lg group-hover:scale-110 transition-transform">
              <i className="fas fa-layer-group"></i>
            </div>
            <span className="text-xl font-extrabold tracking-tight text-slate-800">CorpTech AI</span>
          </div>

          <nav className="flex items-center gap-1 md:gap-6">
            <button 
              onClick={() => setCurrentView('home')}
              className={`px-4 py-2 text-sm font-bold rounded-lg transition-all ${currentView === 'home' ? 'text-blue-600 bg-blue-50' : 'text-slate-600 hover:bg-slate-100'}`}
            >
              ホーム
            </button>
            <button 
              onClick={() => setCurrentView('contact')}
              className={`px-4 py-2 text-sm font-bold rounded-lg transition-all ${currentView === 'contact' ? 'text-blue-600 bg-blue-50' : 'text-slate-600 hover:bg-slate-100'}`}
            >
              お問い合わせ
            </button>
            <div className="h-6 w-px bg-slate-200 mx-2 hidden md:block"></div>
            <button 
              onClick={() => setCurrentView('admin')}
              className={`flex items-center gap-2 px-4 py-2 rounded-full text-sm font-bold transition-all ${
                currentView === 'admin' 
                ? 'bg-slate-900 text-white shadow-lg' 
                : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
              }`}
            >
              <i className="fas fa-user-shield text-xs"></i>
              管理者
            </button>
          </nav>
        </div>
      </header>

      {/* メインコンテンツ */}
      <main className="flex-grow">
        <div className="container mx-auto">
          {currentView === 'home' && <Home />}
          {currentView === 'contact' && <Contact onInquirySubmitted={handleInquirySubmitted} />}
          {currentView === 'admin' && <Admin inquiries={inquiries} onUpdateInquiry={handleUpdateInquiry} />}
        </div>
      </main>

      {/* フッター */}
      <footer className="bg-slate-900 text-slate-400 py-16 px-4">
        <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-12">
          <div className="col-span-1 md:col-span-2">
            <div className="flex items-center gap-2 text-white mb-6">
              <div className="w-7 h-7 bg-blue-600 rounded-lg flex items-center justify-center text-sm">
                <i className="fas fa-layer-group"></i>
              </div>
              <span className="text-xl font-bold">CorpTech AI</span>
            </div>
            <p className="max-w-sm leading-relaxed text-slate-400">
              最先端のAI技術と確かなエンジニアリングで、ビジネスの未来を切り拓きます。私たちは、常にお客様の成功を最優先に考えます。
            </p>
          </div>
          <div>
            <h4 className="text-white font-bold mb-6">リンク</h4>
            <ul className="space-y-3 text-sm">
              <li><button onClick={() => setCurrentView('home')} className="hover:text-white transition-colors">ホーム</button></li>
              <li><button onClick={() => setCurrentView('contact')} className="hover:text-white transition-colors">お問い合わせ</button></li>
              <li><button onClick={() => setCurrentView('admin')} className="hover:text-white transition-colors">管理者ログイン</button></li>
            </ul>
          </div>
          <div>
            <h4 className="text-white font-bold mb-6">公式情報</h4>
            <ul className="space-y-3 text-sm">
              <li className="flex items-center gap-2"><i className="fab fa-twitter"></i> Twitter</li>
              <li className="flex items-center gap-2"><i className="fab fa-linkedin"></i> LinkedIn</li>
              <li className="flex items-center gap-2"><i className="fas fa-envelope"></i> contact@corptech.ai</li>
            </ul>
          </div>
        </div>
        <div className="max-w-7xl mx-auto mt-12 pt-8 border-t border-slate-800 text-center text-xs">
          © 2025 CorpTech AI Inc. All Rights Reserved.
        </div>
      </footer>
    </div>
  );
};

export default App;
