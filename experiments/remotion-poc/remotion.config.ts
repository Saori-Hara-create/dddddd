import {Config} from '@remotion/cli/config';

Config.setPublicDir('../../assets');
Config.setBrowserExecutable(process.env.POC_CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe');
Config.setChromeMode('chrome-for-testing');
Config.setChromiumFlags(Object.fromEntries([
  'no-sandbox', 'disable-setuid-sandbox', 'disable-site-isolation-trials',
  'disable-features', 'disable-client-side-phishing-detection',
  'allow-running-insecure-content', 'enable-unsafe-webgpu', 'no-zygote'
].map(flag => [flag, false])));
Config.setConcurrency(2);
Config.setVideoImageFormat('png');
