"""Build exact-host subscriptions. Usage: python3 build.py"""
from pathlib import Path
import re
from urllib.request import urlopen

def fetch(path):
    with urlopen('https://raw.githubusercontent.com/' + path, timeout=40) as r:
        return r.read().decode('utf-8-sig')

def covers(host, roots):
    labels = host.split('.')
    return any('.'.join(labels[i:]) in roots for i in range(len(labels)-1))

anti = set(fetch('privacy-protection-tools/anti-AD/master/anti-ad-domains.txt').splitlines())
cats = set(fetch('Cats-Team/AdRules/main/domain.txt').splitlines())
away = set(re.findall(r'^127\.0\.0\.1[ \t]+([a-z0-9.-]+)', fetch('AdAway/adaway.github.io/master/hosts.txt'), re.M))
assert min(len(anti),len(cats)) > 30000 and len(away)>2000
protected = set("""
apple.com apple.cn apple.com.cn apple-dns.net apple-cloudkit.com aaplimg.com mzstatic.com
icloud.com icloud.com.cn icloud-content.com icloudcdn.com me.com mac.com cdn-apple.com
cloudflare.com cloudflare.net fastly.net fastly-edge.com akamaized.net akamai.net akamaiedge.net
openai.com openai.org chatgpt.com chat.com oaistatic.com oaistatsig.com oaiusercontent.com
openaimerge.com auth0.com workos.com workoscdn.com stripe.com stripe.network hcaptcha.com
recaptcha.net arkoselabs.com sentry.io datadoghq.com intercom.io intercomcdn.com sendgrid.net
ads.google.com accounts.google.com googleapis.com gstatic.com googleusercontent.com microsoftonline.com live.com
amazonaws.com cloudfront.net azureedge.net windows.net appspot.com github.com githubusercontent.com
""".split())
for path in ['Shadowrocket-AI/main/AppleAI.sgmodule','Apple-ai/main/AppleAI.stoverride','Apple-ai/main/AppleIntelligence.yaml']:
    names = re.findall(r'DOMAIN(?:-SUFFIX)?,([a-z0-9.-]+)',fetch('qjw951215-collab/'+path))
    assert len(names) >= (2 if path.endswith("stoverride") else 20)
    protected.update(names)
base=set(Path('base.txt').read_text().splitlines())
ad=re.compile(r'(^|[.-])(?:ads?|adx|adserv(?:er|ice)?|ads?[a-z]?(?:cdn|sdk|api|img|media|mob|click|view|tracker|exchange|network|tech|push|union|delivery|system|slot)|advert(?:ising|isement|s)?|pagead|cpro|mobads|gdt|bannerads|splashad|adshow|adlog|admaster|adsclick|admarket|adengine|adroll|adform|adnxs|doubleclick|googlesyndication|applovin|inmobi|vungle|unityads|pubmatic|rubiconproject|openx|criteo|pangle|pangolin-sdk|adsrvr|adcolony|adzerk|admarvel|admatic|adtarget|adzone|adsense|adpass|adtraffic|adpartner|adsterra|adwords)[0-9]*(?:[.-]|$)')
def safe(h):
    return (re.fullmatch(r'(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,24}',h)
            and not covers(h,protected)
            and not re.search('apple|icloud|siri|openai|chatgpt|oauth|captcha|login|account|auth|payment|adblock',h))
hosts=sorted(base | {h for h in anti|cats|away if safe(h) and ad.search(h)
                      and sum((covers(h,anti),covers(h,cats),h in away))>=2})
assert all(safe(h) for h in hosts) and 300<len(hosts)<10000
rules=['DOMAIN,'+h+',REJECT' for h in hosts]
print(len(hosts), 'hosts;',len(protected),'protected entries')
for stash in [True,False]:
    header=('name: 轻量去广告\ndesc: 精确匹配广告主机\nrules:\n' if stash else
            '#!name=轻量去广告\n#!desc=精确匹配广告主机\n\n[Rule]\n')
    ext='stoverride' if stash else 'sgmodule'
    Path('AdBlockLite.'+ext).write_text(header+'# Sources and licenses: https://github.com/qjw951215-collab/Shadowrocket-AdBlock/tree/main/notices\n'+''.join(('  - ' if stash else '')+r+'\n' for r in rules))
