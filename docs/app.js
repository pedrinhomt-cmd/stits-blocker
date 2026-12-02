/**
 * Stits Blocker — GitHub Pages Interactive Script
 */
(() => {
  const REPO = 'pedrinhomt-cmd/stits-blocker';
  const REDIRECT_IP = '0.0.0.0';

  const I18N = {
    en: {
      'nav.simulator': 'Simulator',
      'nav.layers': 'Features',
      'nav.compare': 'Compare',
      'nav.wifi': 'Wi-Fi DNS',
      'nav.faq': 'Security & FAQ',
      'nav.download': 'Download .exe',

      'hero.h1.before': 'Focus without ',
      'hero.h1.accent': 'loopholes.',
      'hero.lead': 'Free, open-source Windows guard that blocks websites at the OS hosts layer, stops desktop .exe apps with Firewall rules, and shields smartphones on your Wi-Fi via an embedded local DNS server.',
      'hero.cta.download': 'Download StitsBlocker.exe',
      'hero.cta.github': 'View on GitHub',
      'hero.note.local': 'MIT License • 100% Local • Zero Telemetry',

      'sim.title': 'Test the blocking engine live',
      'sim.desc': 'Paste any distracting URL or toggle presets below. This runs the same domain normalization and subdomain expansion logic used by Stits Blocker on Windows.',
      'sim.input.label': 'Paste a URL or domain to simulate',
      'sim.input.placeholder': 'https://www.instagram.com/reels/xyz...',
      'sim.input.btn': 'Block Domain',
      'sim.input.helper': 'Automatically strips protocols, paths, ports, and expands mobile/API subdomains.',
      'sim.presets.label': 'Toggle built-in presets',
      'sim.metric.base': 'Base Domains',
      'sim.metric.entries': 'Hosts Entries',
      'sim.metric.dns': 'LAN DNS Rules',
      'sim.tab.hosts': 'Windows hosts',
      'sim.tab.dns': 'Wi-Fi DNS :53 Log',
      'sim.copy': 'Copy',
      'sim.copied': 'Copied',

      'layers.title': 'Engineered beyond browser extensions',
      'layers.desc': 'Browser add-ons fail in incognito mode or another browser. Stits Blocker works across Windows processes, Firewall rules, and your local Wi-Fi network.',
      'layers.apps.title': 'Stop distracting .exe apps and games',
      'layers.apps.desc': 'A real-time process watcher powered by psutil closes blocked desktop apps the moment they launch, paired with optional Windows Firewall outbound rules for full isolation.',
      'layers.apps.p1': 'One-click presets for Discord, Telegram, Spotify, Steam, Roblox, and Epic Games',
      'layers.apps.p2': 'Add any running Windows executable or browse any local .exe path',
      'layers.dns.title': 'Shield smartphones over local Wi-Fi',
      'layers.dns.desc': 'Switch on the embedded UDP port 53 DNS resolver (dnslib) so phones and tablets on your network inherit your exact blocklist while clean traffic forwards to 1.1.1.1 and 8.8.8.8.',
      'layers.dns.p1': 'Zero mobile app installation or third-party VPN profiles required',
      'layers.dns.p2': 'Live per-device query stream with instant blocked counters',
      'layers.focus.title': 'Focus sessions with safe hosts restore',
      'layers.focus.desc': 'Run timed deep-work Pomodoro sessions while Stits Blocker stays quiet in your Windows System Tray. Your original hosts file is backed up automatically on first launch.',
      'layers.focus.p1': 'Quick Block All / Unblock All menu right from the Windows taskbar tray',
      'layers.focus.p2': 'One-click restoration of your original Windows hosts file at any time',

      'compare.title': 'How Stits Blocker compares',
      'compare.desc': 'A direct look at OS and LAN defense versus common Windows workarounds.',
      'compare.th.cap': 'Capability',
      'compare.th.ext': 'Browser Extensions',
      'compare.th.hosts': 'Manual hosts File',
      'compare.r1': 'Works in all browsers & incognito mode',
      'compare.r2': 'Auto-expands m., api., and short-link subdomains',
      'compare.r3': 'Instant Windows DNS cache flush',
      'compare.r4': 'Blocks desktop .exe applications + Firewall',
      'compare.r5': 'Blocks smartphones & tablets on local Wi-Fi',
      'compare.r6': 'Automatic hosts backup & 1-click restore',
      'compare.r7': '100% local, MIT open-source, zero telemetry',
      'compare.yes': 'Included',
      'compare.partial': 'Partial',
      'compare.manual': 'Manual',
      'compare.no': 'No',

      'wifi.title': 'Block smartphones in three steps',
      'wifi.desc': 'Point your phone Wi-Fi DNS to your PC local IP and share the exact same blocklist without installing any mobile app.',
      'wifi.s1.title': 'First, enable Local DNS',
      'wifi.s1.desc': 'Open the Wi-Fi DNS tab inside Stits Blocker and switch the embedded UDP server on. Your PC local IP appears immediately.',
      'wifi.s2.title': 'Next, set phone Wi-Fi DNS',
      'wifi.s2.desc': 'In your iOS or Android Wi-Fi settings on the same network, switch DNS from Automatic to Manual and enter your PC local IP.',
      'wifi.s3.title': 'Finally, monitor live logs',
      'wifi.s3.desc': 'Watch blocked mobile domains in real time while allowed queries forward cleanly to Cloudflare (1.1.1.1) or Google (8.8.8.8).',

      'trust.title': 'Auditable security, zero black boxes',
      'trust.desc': 'Every line of Python source code is open under MIT and compiled transparently via GitHub Actions.',
      'trust.i1.strong': 'Why Administrator (UAC) is requested:',
      'trust.i1.text': 'Required solely to edit the Windows hosts file, bind UDP port 53 for local DNS, and manage outbound Firewall rules.',
      'trust.i2.strong': 'Non-destructive hosts editing:',
      'trust.i2.text': 'Only lines inside STITS_BLOCKER markers are modified, and your original hosts file is backed up on first run.',
      'trust.i3.strong': 'Reproducible GitHub Releases:',
      'trust.i3.text': 'Every Windows .exe binary is built directly by GitHub Actions with a published SHA-256 checksum.',
      'trust.verify': 'Verify SHA-256 in PowerShell',

      'faq.q1': 'Will Stits Blocker erase my existing Windows hosts entries?',
      'faq.a1': 'No. Stits Blocker creates an initial backup (hosts.stits_original) inside %LOCALAPPDATA%\\StitsBlocker\\backups and only manages the isolated block between its start and end comment tags.',
      'faq.q2': 'Can I restore everything back to default in one click?',
      'faq.a2': 'Yes. Use the Settings & Backup tab inside the app to restore the original Windows hosts file and remove all managed block entries instantly.',
      'faq.q3': 'Does the local DNS server work outside my home Wi-Fi?',
      'faq.a3': 'It is designed strictly for trusted private/home local networks. Only devices on the same Wi-Fi configured with your PC local IP route DNS through Stits Blocker.',
      'faq.q4': 'Can I run or compile Stits Blocker from source?',
      'faq.a4': 'Yes. Clone the repository with Python 3.11+, install requirements.txt, and run python src/app.py — or run python build_exe.py to compile your own executable locally.',

      'cta.title': 'Take back your focus.',
      'cta.desc': 'Download the standalone Windows executable or inspect the full Python source code on GitHub.',
      'cta.download': 'Download Latest .exe',
      'cta.star': 'Star on GitHub',

      'footer.copy': 'Stits Blocker — Open-source under the MIT License.',
      'footer.releases': 'Releases',
      'footer.security': 'Security Policy',
      'footer.contributing': 'Contributing',
      'footer.license': 'MIT License'
    },
    pt: {
      'nav.simulator': 'Simulador',
      'nav.layers': 'Recursos',
      'nav.compare': 'Comparativo',
      'nav.wifi': 'DNS Wi-Fi',
      'nav.faq': 'Segurança & FAQ',
      'nav.download': 'Baixar .exe',

      'hero.h1.before': 'Foco sem ',
      'hero.h1.accent': 'brechas.',
      'hero.lead': 'Guardião de foco open source para Windows que bloqueia sites no arquivo hosts do sistema, encerra apps .exe com regras de Firewall e protege celulares no seu Wi-Fi via DNS local embutido.',
      'hero.cta.download': 'Baixar StitsBlocker.exe',
      'hero.cta.github': 'Ver no GitHub',
      'hero.note.local': 'Licença MIT • 100% Local • Sem Telemetria',

      'sim.title': 'Teste o motor de bloqueio ao vivo',
      'sim.desc': 'Cole qualquer URL distrativa ou ative presets abaixo. Este simulador executa a mesma lógica de normalização e expansão de subdomínios usada pelo Stits Blocker no Windows.',
      'sim.input.label': 'Cole uma URL ou domínio para simular',
      'sim.input.placeholder': 'https://www.instagram.com/reels/xyz...',
      'sim.input.btn': 'Bloquear Domínio',
      'sim.input.helper': 'Remove protocolos, caminhos e portas automaticamente e expande subdomínios mobile/API.',
      'sim.presets.label': 'Ative ou desative presets prontos',
      'sim.metric.base': 'Domínios Base',
      'sim.metric.entries': 'Linhas no Hosts',
      'sim.metric.dns': 'Regras DNS LAN',
      'sim.tab.hosts': 'Windows hosts',
      'sim.tab.dns': 'Log DNS Wi-Fi :53',
      'sim.copy': 'Copiar',
      'sim.copied': 'Copiado',

      'layers.title': 'Muito além de extensões',
      'layers.desc': 'Extensões falham em aba anônima ou em outro navegador. O Stits Blocker atua diretamente nos processos do Windows, no Firewall e na sua rede Wi-Fi.',
      'layers.apps.title': 'Bloqueie apps .exe e jogos',
      'layers.apps.desc': 'Um monitor em tempo real com psutil encerra aplicativos bloqueados assim que abrem, combinado com regras de saída no Windows Firewall para isolamento total.',
      'layers.apps.p1': 'Presets em 1 clique para Discord, Telegram, Spotify, Steam, Roblox e Epic Games',
      'layers.apps.p2': 'Adicione qualquer executável aberto no Windows ou selecione o arquivo .exe',
      'layers.dns.title': 'Proteja celulares no Wi-Fi local',
      'layers.dns.desc': 'Ligue o servidor DNS UDP na porta 53 (dnslib) para que celulares e tablets herdem sua lista de bloqueio enquanto o tráfego limpo segue para 1.1.1.1 e 8.8.8.8.',
      'layers.dns.p1': 'Sem instalar nenhum aplicativo no celular nem VPN de terceiros',
      'layers.dns.p2': 'Logs ao vivo por dispositivo com contadores instantâneos de bloqueios',
      'layers.focus.title': 'Modo Foco com restauração segura',
      'layers.focus.desc': 'Execute sessões Pomodoro enquanto o Stits Blocker fica discreto na bandeja do Windows. Um backup automático do seu arquivo hosts original é salvo na primeira execução.',
      'layers.focus.p1': 'Atalhos rápidos de Bloquear Tudo / Desbloquear Tudo direto na bandeja',
      'layers.focus.p2': 'Restauração em 1 clique do arquivo hosts original do Windows',

      'compare.title': 'Comparativo direto',
      'compare.desc': 'Veja como a defesa no sistema operacional e no Wi-Fi supera soluções paliativas.',
      'compare.th.cap': 'Capacidade',
      'compare.th.ext': 'Extensões de Navegador',
      'compare.th.hosts': 'Editar hosts na mão',
      'compare.r1': 'Funciona em todos os navegadores e aba anônima',
      'compare.r2': 'Expande subdomínios m., api. e links curtos automaticamente',
      'compare.r3': 'Flush instantâneo do cache DNS do Windows',
      'compare.r4': 'Bloqueia aplicativos desktop .exe + Windows Firewall',
      'compare.r5': 'Bloqueia celulares e tablets no Wi-Fi local',
      'compare.r6': 'Backup automático do hosts e restauração em 1 clique',
      'compare.r7': '100% local, open source (MIT) e sem telemetria',
      'compare.yes': 'Incluso',
      'compare.partial': 'Parcial',
      'compare.manual': 'Manual',
      'compare.no': 'Não',

      'wifi.title': 'Bloqueie celulares em três passos',
      'wifi.desc': 'Aponte o DNS do Wi-Fi do celular para o IP local do seu PC e compartilhe exatamente a mesma lista sem instalar nada no aparelho.',
      'wifi.s1.title': 'Primeiro, ligue o DNS Local',
      'wifi.s1.desc': 'Abra a aba DNS Wi-Fi no Stits Blocker e ative o servidor UDP embutido. O IP local do seu computador aparece imediatamente.',
      'wifi.s2.title': 'Depois, ajuste o DNS do celular',
      'wifi.s2.desc': 'Nas configurações de Wi-Fi do Android ou iOS na mesma rede, mude o DNS para Manual e informe o IP local do seu PC.',
      'wifi.s3.title': 'Por fim, acompanhe os logs',
      'wifi.s3.desc': 'Veja os domínios bloqueados em tempo real nos celulares enquanto consultas liberadas seguem para 1.1.1.1 ou 8.8.8.8.',

      'trust.title': 'Segurança auditável e transparente',
      'trust.desc': 'Todo o código Python é aberto sob licença MIT e compilado de forma transparente via GitHub Actions.',
      'trust.i1.strong': 'Por que pede Administrador (UAC):',
      'trust.i1.text': 'Necessário apenas para editar o arquivo hosts do Windows, abrir a porta UDP 53 do DNS local e gerenciar regras do Firewall.',
      'trust.i2.strong': 'Edição segura e reversível:',
      'trust.i2.text': 'Apenas as linhas dentro dos marcadores do Stits Blocker são alteradas, e um backup do hosts original é salvo na primeira execução.',
      'trust.i3.strong': 'Releases reproduzíveis no GitHub:',
      'trust.i3.text': 'Cada executável .exe é compilado diretamente pelo GitHub Actions acompanhado do checksum SHA-256.',
      'trust.verify': 'Verifique o SHA-256 no PowerShell',

      'faq.q1': 'O Stits Blocker apaga minhas entradas antigas do arquivo hosts?',
      'faq.a1': 'Não. Ele cria um backup inicial (hosts.stits_original) em %LOCALAPPDATA%\\StitsBlocker\\backups e gerencia apenas o bloco isolado entre seus comentários de início e fim.',
      'faq.q2': 'Posso restaurar tudo ao padrão original em 1 clique?',
      'faq.a2': 'Sim. Na aba Config & Backup dentro do aplicativo, você restaura o arquivo hosts original do Windows e remove todas as regras instantaneamente.',
      'faq.q3': 'O servidor DNS local funciona fora do meu Wi-Fi doméstico?',
      'faq.a3': 'Ele foi projetado para redes locais privadas/domésticas confiáveis. Apenas aparelhos no mesmo Wi-Fi configurados com o IP do seu PC passam pelo DNS do Stits Blocker.',
      'faq.q4': 'Posso rodar ou compilar a partir do código-fonte?',
      'faq.a4': 'Sim. Clone o repositório com Python 3.11+, instale requirements.txt e execute python src/app.py — ou rode python build_exe.py para gerar seu próprio executável.',

      'cta.title': 'Retome seu foco hoje.',
      'cta.desc': 'Baixe o executável pronto para Windows ou audite o código-fonte completo em Python no GitHub.',
      'cta.download': 'Baixar Último .exe',
      'cta.star': 'Dar Estrela no GitHub',

      'footer.copy': 'Stits Blocker — Open source sob Licença MIT.',
      'footer.releases': 'Releases',
      'footer.security': 'Política de Segurança',
      'footer.contributing': 'Como Contribuir',
      'footer.license': 'Licença MIT'
    }
  };

  function normalizeDomain(inputText) {
    if (!inputText) return '';
    let text = inputText.trim().toLowerCase();
    if (!text.startsWith('http://') && !text.startsWith('https://')) {
      text = 'http://' + text;
    }
    try {
      const parsed = new URL(text);
      let hostname = parsed.hostname.split(':')[0];
      if (hostname.startsWith('www.')) hostname = hostname.slice(4);
      return hostname.replace(/[^a-z0-9.-]/g, '').replace(/^\.+|\.+$/g, '');
    } catch {
      let clean = inputText.trim().toLowerCase().replace(/^https?:\/\//, '');
      clean = clean.split('/')[0].split('?')[0].split(':')[0];
      if (clean.startsWith('www.')) clean = clean.slice(4);
      return clean.replace(/[^a-z0-9.-]/g, '').replace(/^\.+|\.+$/g, '');
    }
  }

  function getExpandedSubdomains(domain) {
    const norm = normalizeDomain(domain);
    if (!norm || !norm.includes('.')) return [];
    const variants = [norm, `www.${norm}`];

    if (norm.includes('facebook')) {
      variants.push('m.facebook.com', 'touch.facebook.com', 'l.facebook.com', 'upload.facebook.com', 'static.xx.fbcdn.net');
    } else if (norm.includes('instagram')) {
      variants.push('m.instagram.com', 'i.instagram.com', 'graph.instagram.com', 'api.instagram.com');
    } else if (norm.includes('tiktok')) {
      variants.push('m.tiktok.com', 'v16-webapp-prime.tiktok.com', 'api.tiktokv.com');
    } else if (norm.includes('youtube')) {
      variants.push('m.youtube.com', 'youtu.be', 'music.youtube.com');
    } else if (norm.includes('twitter') || norm.includes('x.com')) {
      variants.push('mobile.twitter.com', 'api.twitter.com', 'x.com', 'www.x.com', 'mobile.x.com');
    } else if (norm.includes('whatsapp')) {
      variants.push('web.whatsapp.com', 'mmg.whatsapp.net', 'pps.whatsapp.net');
    }
    return [...new Set(variants)];
  }

  const blockedDomains = new Set(['instagram.com', 'tiktok.com', 'youtube.com']);
  let activeOutputTab = 'hosts';
  let currentLang = 'en';

  const simCodeEl = document.getElementById('sim-code');
  const metricBaseEl = document.getElementById('metric-base');
  const metricEntriesEl = document.getElementById('metric-entries');
  const metricDnsEl = document.getElementById('metric-dns');
  const presetButtons = Array.from(document.querySelectorAll('.preset-chip'));
  const tabButtons = Array.from(document.querySelectorAll('.sim-tab'));
  const simForm = document.getElementById('sim-form');
  const simInput = document.getElementById('sim-input');
  const copyBtn = document.getElementById('sim-copy-btn');

  function getPlainOutputText() {
    const domains = Array.from(blockedDomains);
    const expanded = [];
    domains.forEach((d) => {
      getExpandedSubdomains(d).forEach((v) => {
        if (!expanded.includes(v)) expanded.push(v);
      });
    });

    if (activeOutputTab === 'hosts') {
      return [
        '# >>> STITS_BLOCKER_START >>>',
        `# Managed automatically by Stits Blocker - Base domains: ${domains.length}`,
        ...expanded.map((v) => `${REDIRECT_IP} ${v}`),
        '# <<< STITS_BLOCKER_END <<<'
      ].join('\n');
    }

    return [
      '[DNS :53] Local Wi-Fi server listening on 192.168.1.100:53',
      ...domains.slice(0, 6).map((d, idx) => {
        const client = `192.168.1.${40 + idx * 3}`;
        const sub = getExpandedSubdomains(d)[2] || `www.${d}`;
        return `[BLOCKED] ${client} -> A ${sub} -> ${REDIRECT_IP} (0ms)`;
      }),
      '[FORWARD] 192.168.1.40 -> A github.com -> 1.1.1.1 (14ms)'
    ].join('\n');
  }

  function escapeHtml(str) {
    return str.replace(/[&<>"']/g, (m) => ({
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#39;'
    }[m]));
  }

  function renderSimulator() {
    const domains = Array.from(blockedDomains);
    const expanded = [];
    domains.forEach((d) => {
      getExpandedSubdomains(d).forEach((v) => {
        if (!expanded.includes(v)) expanded.push(v);
      });
    });

    if (metricBaseEl) metricBaseEl.textContent = String(domains.length);
    if (metricEntriesEl) metricEntriesEl.textContent = String(expanded.length);
    if (metricDnsEl) metricDnsEl.textContent = String(domains.length * 2);

    presetButtons.forEach((btn) => {
      const dom = btn.getAttribute('data-domain');
      const isBlocked = blockedDomains.has(dom);
      btn.setAttribute('aria-pressed', String(isBlocked));
      const statusSpan = btn.querySelector('.chip-status');
      if (statusSpan) {
        statusSpan.textContent = isBlocked
          ? (currentLang === 'pt' ? 'Bloqueado' : 'Blocked')
          : (currentLang === 'pt' ? 'Livre' : 'Open');
      }
    });

    if (!simCodeEl) return;

    if (activeOutputTab === 'hosts') {
      const htmlLines = [
        `<span class="tok-tag"># &gt;&gt;&gt; STITS_BLOCKER_START &gt;&gt;&gt;</span>`,
        `<span class="tok-comment"># Managed automatically by Stits Blocker - Total: ${domains.length} base domains</span>`,
        ...(expanded.length
          ? expanded.map((v) => `<span class="tok-ip">${REDIRECT_IP}</span> <span class="tok-domain">${escapeHtml(v)}</span>`)
          : [`<span class="tok-comment"># (No domains active — toggle a preset or enter a URL)</span>`]),
        `<span class="tok-tag"># &lt;&lt;&lt; STITS_BLOCKER_END &lt;&lt;&lt;</span>`
      ];
      simCodeEl.innerHTML = htmlLines.join('\n');
    } else {
      const logHtml = [
        `<span class="tok-tag">[DNS :53]</span> Local Wi-Fi server listening on <span class="tok-domain">192.168.1.100:53</span>`,
        ...(domains.length
          ? domains.slice(0, 7).map((d, idx) => {
              const client = `192.168.1.${40 + idx * 3}`;
              const sub = getExpandedSubdomains(d)[2] || `www.${d}`;
              return `<span class="tok-ip">[BLOCKED]</span> ${client} -&gt; A <span class="tok-domain">${escapeHtml(sub)}</span> -&gt; <span class="tok-ip">${REDIRECT_IP}</span>`;
            })
          : [`<span class="tok-comment">[IDLE] No blocked domains active on LAN DNS.</span>`]),
        `<span class="tok-ok">[FORWARD]</span> 192.168.1.40 -&gt; A <span class="tok-domain">github.com</span> -&gt; <span class="tok-ok">1.1.1.1 (14ms)</span>`
      ];
      simCodeEl.innerHTML = logHtml.join('\n');
    }
  }

  presetButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const dom = btn.getAttribute('data-domain');
      if (!dom) return;
      if (blockedDomains.has(dom)) blockedDomains.delete(dom);
      else blockedDomains.add(dom);
      renderSimulator();
    });
  });

  if (simForm && simInput) {
    simForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const norm = normalizeDomain(simInput.value);
      if (!norm || !norm.includes('.')) {
        simInput.focus();
        return;
      }
      blockedDomains.add(norm);
      simInput.value = '';
      renderSimulator();
    });
  }

  tabButtons.forEach((tab) => {
    tab.addEventListener('click', () => {
      activeOutputTab = tab.getAttribute('data-tab') || 'hosts';
      tabButtons.forEach((t) => t.setAttribute('aria-selected', String(t === tab)));
      renderSimulator();
    });
  });

  if (copyBtn) {
    copyBtn.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(getPlainOutputText());
        const label = copyBtn.querySelector('[data-i18n]');
        if (label) {
          label.textContent = I18N[currentLang]['sim.copied'];
          setTimeout(() => {
            label.textContent = I18N[currentLang]['sim.copy'];
          }, 1600);
        }
      } catch {}
    });
  }

  document.querySelectorAll('.faq-trigger').forEach((trigger) => {
    trigger.addEventListener('click', () => {
      const item = trigger.closest('.faq-item');
      if (!item) return;
      const isOpen = item.getAttribute('data-open') === 'true';
      item.setAttribute('data-open', String(!isOpen));
      trigger.setAttribute('aria-expanded', String(!isOpen));
    });
  });

  const langToggleBtn = document.getElementById('lang-toggle');

  function applyLanguage(lang) {
    currentLang = lang === 'pt' ? 'pt' : 'en';
    document.documentElement.lang = currentLang === 'pt' ? 'pt-BR' : 'en';
    const dict = I18N[currentLang];

    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const key = el.getAttribute('data-i18n');
      if (key && dict[key]) el.textContent = dict[key];
    });

    document.querySelectorAll('[data-i18n-placeholder]').forEach((el) => {
      const key = el.getAttribute('data-i18n-placeholder');
      if (key && dict[key]) el.setAttribute('placeholder', dict[key]);
    });

    if (langToggleBtn) {
      langToggleBtn.textContent = currentLang === 'pt' ? 'EN' : 'PT-BR';
      langToggleBtn.setAttribute(
        'aria-label',
        currentLang === 'pt' ? 'Switch language to English' : 'Mudar idioma para Português'
      );
    }

    renderSimulator();
  }

  if (langToggleBtn) {
    langToggleBtn.addEventListener('click', () => {
      const next = currentLang === 'en' ? 'pt' : 'en';
      try { localStorage.setItem('stits_blocker_lang', next); } catch {}
      applyLanguage(next);
    });
  }

  let savedLang = null;
  try { savedLang = localStorage.getItem('stits_blocker_lang'); } catch {}
  if (savedLang === 'pt' || savedLang === 'en') {
    applyLanguage(savedLang);
  } else if (navigator.language && navigator.language.toLowerCase().startsWith('pt')) {
    applyLanguage('pt');
  } else {
    applyLanguage('en');
  }

  const releaseTagEl = document.getElementById('release-version');
  if (releaseTagEl && window.location.protocol.startsWith('http')) {
    fetch(`https://api.github.com/repos/${REPO}/releases/latest`, {
      headers: { Accept: 'application/vnd.github+json' }
    })
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (data && data.tag_name) releaseTagEl.textContent = data.tag_name;
      })
      .catch(() => {});
  }

  const reducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const revealEls = document.querySelectorAll('[data-reveal]');

  if (!reducedMotion && 'IntersectionObserver' in window && revealEls.length) {
    document.documentElement.classList.add('has-motion');
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const delay = entry.target.getAttribute('data-delay');
            if (delay) entry.target.style.transitionDelay = `${delay}ms`;
            entry.target.classList.add('is-visible');
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.02, rootMargin: '0px 0px 80px 0px' }
    );
    revealEls.forEach((el) => io.observe(el));
  }
})();
