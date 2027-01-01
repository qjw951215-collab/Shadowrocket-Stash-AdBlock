"""Build exact-host and HTTPS subscriptions. Usage: python3 build.py"""
from pathlib import Path
import re
from urllib.request import urlopen

def fetch(path):
    url = path if path.startswith('https://') else 'https://raw.githubusercontent.com/' + path
    with urlopen(url, timeout=40) as r:
        return r.read().decode('utf-8-sig')

def covers(host, roots):
    labels = host.split('.')
    return any('.'.join(labels[i:]) in roots for i in range(len(labels)-1))

anti = set(fetch('privacy-protection-tools/anti-AD/master/anti-ad-domains.txt').splitlines())
cats = set(fetch('Cats-Team/AdRules/main/domain.txt').splitlines())
away = set(re.findall(r'^127\.0\.0\.1[ \t]+([a-z0-9.-]+)', fetch('AdAway/adaway.github.io/master/hosts.txt'), re.M))
assert min(len(anti),len(cats)) > 30000 and len(away)>2000
def domains(text):
    # Only unconditional DNS rules. Never translate URL paths or cosmetic filters.
    return set(re.findall(r'^\|\|([a-z0-9.-]+)\^$', text, re.M))

guard_text = fetch('https://adguardteam.github.io/AdGuardSDNSFilter/Filters/filter.txt')
light_text = fetch('hagezi/dns-blocklists/main/adblock/light.txt')
china_text = fetch('easylist/easylistchina/master/easylistchina.txt')
guard, light, china = map(domains, (guard_text, light_text, china_text))
# AWAvenue is a GPLv3 upstream focused on mobile and splash ads.
# Preserve all unconditional domain rules, including their suffix semantics,
# except for the existing service protection boundaries and upstream exceptions.
awa_text = fetch('TG-Twilight/AWAvenue-Ads-Rule/main/AWAvenue-Ads-Rule.txt')
awa = domains(awa_text)
awa_exceptions = set(re.findall(r'^@@\|\|([a-z0-9.-]+)\^\|?$', awa_text, re.M))
if not 400 <= len(awa) <= 5000:
    raise ValueError('Incomplete or unusually large AWAvenue source')
steven = set(re.findall(r'^0\.0\.0\.0[ \t]+([a-z0-9.-]+)(?=\s|$)',
                        fetch('StevenBlack/hosts/master/hosts'), re.M))
assert len(guard)>80000 and len(light)>30000 and len(china)>2000 and len(steven)>40000
exceptions = set(re.findall(r'^@@\|\|([a-z0-9.-]+)\^\|?$', '\n'.join(
    [guard_text, light_text, china_text]), re.M))
assert len(exceptions) > 30
protected = exceptions | set("""
weixin.qq.com weixinbridge.com wechat.com wechatpay.cn tenpay.com
kraken.com kraken.app krakenassets.com krak.app krak.com bybit.com bybitglobal.com bybit.eu bybit.cloud bybitcard.com
alipay.com alipay.cn alipayobjects.com alipayplus.com antgroup.com aliyuncs.com
unionpay.com unionpayintl.com 95516.com paypal.com paypalobjects.com visa.com mastercard.com
icbc.com.cn abchina.com abchina.com.cn boc.cn bankofchina.com ccb.com ccb.com.cn
bankcomm.com cmbchina.com cmbc.com.cn psbc.com spdb.com.cn cib.com.cn cgbchina.com.cn
citicbank.com pingan.com pingan.com.cn hxb.com.cn bankofbeijing.com.cn 95599.cn
chase.com citi.com hsbc.com bankofamerica.com wellsfargo.com discover.com americanexpress.com

apple-relay.com apple-mapkit.com apple.news siri.com
apple.com apple.cn apple.com.cn apple-dns.net apple-cloudkit.com aaplimg.com mzstatic.com
icloud.com icloud.com.cn icloud-content.com icloudcdn.com me.com mac.com cdn-apple.com
cloudflare.com cloudflare.net fastly.net fastly-edge.com akamaized.net akamai.net akamaiedge.net
openai.com openai.org chatgpt.com chat.com oai.com oai.live chatgptusercontent.com openaiapi-site.azureedge.net oaistatic.com oaistatsig.com oaiusercontent.com
openaimerge.com auth0.com workos.com workoscdn.com stripe.com stripe.network hcaptcha.com
statsig.com statsigapi.net statsigcdn.com
recaptcha.net arkoselabs.com sentry.io datadoghq.com intercom.io intercomcdn.com sendgrid.net
ads.google.com accounts.google.com googleapis.com gstatic.com googleusercontent.com microsoftonline.com live.com
amazonaws.com cloudfront.net azureedge.net windows.net appspot.com github.com githubusercontent.com
jpush.io pkoplink.com szbdyd.com xycdn.com
log1.cmpassport.com safebrowsing.urlsec.qq.com apd-pcdnwxnat.teg.tencent-cloud.net
lives.l.ott.video.qq.com video.dispatch.tc.qq.com
""".split())
# The Stash cloud list uses suffix rules for OpenAI and ChatGPT subdomains.
ai_sources = {
    'Apple-ai/main/SiriAI.stoverride': (15, {'apple.com', 'icloud.com'}),
    'Apple-ai/main/SiriAI.yaml': (20, {'guzzoni.apple.com', 'apple-relay.apple.com', 'openai.com', 'chatgpt.com'}),
    'Shadowrocket-AI/main/AppleAI.sgmodule': (20, {'guzzoni.apple.com', 'openai.com', 'chatgpt.com'}),
    'Apple-ai/main/AppleAI.stoverride': (2, {'guzzoni.apple.com', 'smoot.apple.com'}),
    'Apple-ai/main/AppleIntelligence.yaml': (19, {'apple-relay.apple.com', 'openai.com', 'chatgpt.com'}),
}
for path, (minimum, required) in ai_sources.items():
    names = set(re.findall(r'domain(?:-suffix)?,([a-z0-9.-]+)', fetch('qjw951215-collab/'+path).lower()))
    if len(names) < minimum or not required <= names:
        raise ValueError('Incomplete AI rules: ' + path)
    protected.update(names)

# Check both exact domains and children of suffix rules even with Python -O.
def check_ai(blocked):
    for host in blocked:
        if covers(host, protected):
            raise ValueError('Protected service matched: ' + host)

for probe in ('guzzoni.apple.com', 'api-siri-prod.apple.com', 'apple-relay.cloudflare.com',
              'gateway.icloud.com', 'api.openai.com', 'chatgpt.com', 'auth.openai.com',
              'cdn.oaistatic.com', 'files.oaiusercontent.com', 'challenges.cloudflare.com'):
    if not covers(probe, protected):
        raise ValueError('Missing AI protection: ' + probe)

base={line.strip().lower() for line in Path('base.txt').read_text().splitlines()
      if line.strip() and not line.lstrip().startswith('#')}
ad=re.compile(r'(^|[.-])(?:ads?|adx|adserv(?:er|ice)?|ads?[a-z]?(?:cdn|sdk|api|img|media|mob|click|view|tracker|exchange|network|tech|push|union|delivery|system|slot)|advert(?:ising|isement|s)?|pagead|cpro|mobads|gdt|bannerads|splashad|adshow|adlog|admaster|adsclick|admarket|adengine|adroll|adform|adnxs|doubleclick|googlesyndication|applovin|inmobi|vungle|unityads|pubmatic|rubiconproject|openx|criteo|pangle|pangolin-sdk|adsrvr|adcolony|adzerk|admarvel|admatic|adtarget|adzone|adsense|adpass|adtraffic|adpartner|adsterra|adwords)[0-9]*(?:[.-]|$)')
def safe(h):
    return (re.fullmatch(r'(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,24}',h)
            and not covers(h,protected)
            and not re.search('apple|icloud|siri|openai|chatgpt|oauth|captcha|login|account|auth|pay|bank|wallet|cashier|captcha|verify|securelogin|wechat|weixin|unionpay|adblock',h))
# One vote per project. Hosts files only vote for an exact DNS name.
sources = (anti, cats, guard, light, china)
mobile = re.compile(r'(^|[.-])(?:iad|adsense|adpush|adnet|adunion|adn|admob|admanager|'
    r'adsbygoogle|adsystem|adsdk|adengine|adsrv|adserver|adexchange|adtech|'
    r'adx|adstore|advideo|video-ad|rewarded|nativeads|inappads|'
    r'advertising|adbroker|admedia|adclick|adnetwork|adcolony|'
    r'ironSource|unity3dads|chartboost|supersonicads|smartadserver|'
    r'advertisingcloud|amazon-adsystem|moatads|bidswitch|taboola|outbrain|'
    r'casalemedia|smartadserver|indexexchange|adsmoloco|bidder|rtb|prebid|'
    r'tanx|alimama|baidustatic-ad|mobvista|mintegral|adkwai|adashx|adspub|'
    r'adsdk|adserving|adimg|adlaunch|adreq|adv|ssp|dsp|adpush|advt|'
    r'advert|banner|adshow|adsense|adsystem|adexchange|adtracking|'
    r'adxserver|adservice|adtrack|ad-delivery|adstir|adzerk|adform|'
    r'adflex|adfox|adsafeprotected|adroll|adscale|adsrvr|adtraffic|adtechus)'
    r'[0-9]*(?:[.-]|$)', re.I)
# Strong ad-serving labels only. Shared platform roots are never inferred.
delivery = re.compile(
    r'(^|[.-])(?:adserver|adsrv|adserving|adexchange|admanager|adnetwork|'
    r'adsdk|adlaunch|adreq|adtrack|adtracking|adclick|adimg|adstore|'
    r'advideo|video-ad|adpush|adunion|adsystem|adnet|adslot|adstream|'
    r'adbanner|bannerads|splashads?|adloader|advertising|adverts?|'
    r'adbox|adgeo|adping|adsfile|adstat|adsstat|adstattrack|adsdkapi|adsapi|adsense|adpushup|adview|adzerk|adform|adflux|admedia|'
    r'clickads|popads|popunder|popcash|adpop|adsterra|adservice|'
    r'prebid|adbid|adserverpub|adsense|adsbygoogle|'
    r'adsdelivery|adtraffic|adtech|adstats|adrotate|adtag|adrequest|'
    r'advertisement|adzone|adunit|adcode|adserve|'
    r'adnxs|taboola|outbrain|criteo|smartadserver|chartboost|'
    r'vungle|supersonicads|amazon-adsystem|moatads|bidswitch|'
    r'tanx|adkwai|mintegral|adsmoloco|pangolin|admob|adcolony)'
    r'[0-9]*(?:[.-]|$)')
selected = set()
for h in set.union(*sources, away, steven):
    if not (ad.search(h) or mobile.search(h) or delivery.search(h) or h in china):
        continue
    if not safe(h) or len(h)>253 or h.startswith(('www.', 'support.', 'help.', 'docs.')):
        continue
    votes = sum(covers(h, src) for src in sources) + (h in away) + (h in steven)
    if ((ad.search(h) or delivery.search(h)) and votes>=2) or (mobile.search(h) and votes>=3) or (
            h in china and votes>=4 and (h in guard or h in light)):
        selected.add(h)
# Reviewed host families. Emit exact matches only, never the shared CDN suffix.
video_ads = re.compile(r'v[0-9]+(?:-[a-z0-9]+)*-reading-ad\.qznovelvod\.com')
shared_ads = re.compile(
    r'(?:ads[0-9]+-normal(?:-[a-z0-9]+)?\.zijieapi\.com|pangolin\.snssdk\.com|'
    r'p[0-9]+-ad-sign\.byteimg\.com|(?:p[0-9]+-be-pack-sign|sf[0-9]+-be-pack|'
    r'lf[0-9]+-ad-union-sdk)\.pglstatp-toutiao\.com)')
candidates = set.union(*sources)
video = {h for h in candidates if video_ads.fullmatch(h) and safe(h)}
shared = {h for h in candidates if shared_ads.fullmatch(h) and safe(h)}
assert 1 <= len(video) <= 150 and 1 <= len(shared) <= 150
print('Reading ads:', len(video), 'shared ads:', len(shared))
selected.update(video | shared)
# Domestic high-confidence creative/SDK host families; only actual exact names
# present in at least one existing source, never the shared service suffix.
cn_ad_family = re.compile(
    r'(?:ads-(?:splash-[iv][0-9]+|[iv][0-9]+|[a-z]+-s[0-9]+|static)\.xhscdn\.com|'
    r'pangolin-[a-z0-9]+\.snssdk\.com|ad(?:js-[a-z0-9-]+\.e|\.v[0-9]+)\.kuaishou\.com|'
    r'adse[a-z0-9]*\.ximalaya\.com|sax[0-9]+\.sina\.com\.cn|'
    r'global-ad-[a-z0-9-]+\.alb\.xiaomi\.com)')
cn_family = {h for h in candidates if cn_ad_family.fullmatch(h) and safe(h) and len(h) <= 253}
selected.update(cn_family)
# Keep shared content, sign-in, messaging and push hosts out of exact DNS blocks.
shared_services = set("""
weibo.com weibo.cn api.weibo.cn api.weibo.com mapi.weibo.com m.weibo.cn
passport.weibo.com login.sina.com.cn push.mcp.weibo.cn gw5.push.mcp.weibo.cn
gw6.push.mcp.weibo.cn dp.im.weibo.cn sinaimg.cn sax.sina.com.cn
xiaohongshu.com xhscdn.com edith.xiaohongshu.com sns-webpic-qc.xhscdn.com
kuaishou.com gifshow.com yximgs.com qznovelvod.com byteimg.com zijieapi.com
snssdk.com fqnovel.com wukong.com www.wukong.com hongguoduanju.com
""".split())
print('Domestic reviewed host families:', len(cn_family))
# Only exact names found in the source lists, never entire SDK suffixes.
assets = {'adstatic.zhihu.com', 'adimg.uve.weibo.com', 'bootpreload.uve.weibo.com',
          'ad.browser.qq.com', 'admob.xiaomi.com'}
networks = {'anythinktech.com', 'sigmob.cn', 'tanx.com', 'domob.cn',
            'adkwai.com', 'adsmoloco.com', 'supersonicads.com', 'chartboost.com',
            'mintegral.com', 'ironsrc.com', 'pangle.io'}
# Additional mobile ad exchanges, SDK delivery and bidding infrastructure.
networks.update("""
adsame.com miaozhen.com l.qq.com e.qq.com youmi.net adwo.com adukwai.com
mobgi.com adchina.com applvn.com inmobicdn.net adriver.ru teads.tv
startappservice.com startappnetwork.com startappexchange.com rayjump.com
nend.net liftoff.io inner-active.mobi cauly.co.kr admost.com adfurikun.jp
i-mobile.co.jp googleadservices.com yandexadexchange.net tapjoyads.com
presage.io ironsrc.mobi adxcel.com adingo.jp
""".split())
# Exact hosts from dedicated ad exchanges, SDKs and creative delivery networks.
networks.update("""
doubleclick.net googlesyndication.com applovin.com applovin.net unityads.unity3d.com
vungle.com inmobi.com inmobi.cn moloco.com mobvista.com mintegral.net
pangolin-sdk-toutiao.com pglstatp-toutiao.com pangolin-sdk.com
gdt.qq.com mobads.baidu.com adcolony.com
adnxs.com rubiconproject.com pubmatic.com openx.net criteo.com criteo.net
adsrvr.org amazon-adsystem.com casalemedia.com
bidswitch.net smartadserver.com adform.net taboola.com outbrain.com
adroll.com moatads.com indexww.com yieldmo.com sharethrough.com
lijit.com 33across.com contextweb.com admanmedia.com sonobi.com
smaato.net smaato.com mopub.com tapjoy.com fyber.com
adjoe.io startapp.com applifier.com unityads.unity.cn
adsafeprotected.com doubleverify.com serving-sys.com adtelligent.com
""".split())
skip_labels = {'www', 'support', 'help', 'docs', 'developer', 'mail', 'demo',
               'preview', 'admin', 'survey', 'dashboard', 'status', 'consent',
               'blog', 'news', 'sitemonitor', 'adtest', 'eagledemo'}
for h in candidates:
    if h in assets or (h not in networks and covers(h, networks)
            and sum(covers(h, src) for src in sources) >= 2
            and not skip_labels.intersection(h.split('.'))):
        if safe(h) and len(h) <= 253:
            selected.add(h)
# AdAway also contains analytics, crash reporting and shared infrastructure.
# Only accept exact entries under reviewed ad networks, corroborated by
# another DNS list (not StevenBlack, which itself incorporates AdAway).
away_ads = set("""
206ads.com 247realmedia.com 2mdn.net 33across.com 360yield.com 3lift.com
aarki.net aaxads.com ad6media.fr adap.tv adapex.io adblade.com adbro.me
adfalcon.com adforgames.com adformdsp.net adfurikun.jp adgear.com adgrx.com
adhitzads.com adhood.com adingo.jp admedo.com admixer.net admost.com
adnium.com adotube.com adsame.com adsbynimbus.com adsmogo.mobi adsmogo.net
adsmogo.org adsniper.ru adsplay.net adspruce.com adsymptotic.com adtheorent.com
adtimaserver.vn adversal.com advertnative.com amoad.com appads.com autoads.asia
avazunativeads.com biddingx.com bidgear.com bidr.io everestads.net i2ad.jp
lgsmartad.com microad.jp microad.net msads.net polyad.net samsungads.com
snapads.com tapjoyads.com uberads.com xad.com mediav.com rayjump.com
lijit.com tremorhub.com mookie1.com moatpixel.com exelator.com rfihub.com
openx.net pubmatic.com contextweb.com casalemedia.com adtech.de
inmobi.com inmobicdn.net mobvista.com mintegral.com vungle.com
applovin.com unityads.unity3d.com supersonicads.com chartboost.com
adcolony.com smaato.net presage.io pangle.io youmi.net sigmob.cn
rubiconproject.com criteo.com criteo.net amazon-adsystem.com
""".split())
away_skip = skip_labels | {'policy', 'privacy', 'consent-manager', 'optout',
                           'login', 'account', 'legal', 'support', 'corp'}
away_extra = {h for h in away - selected - base
              if safe(h) and len(h) <= 253 and covers(h, away_ads)
              and not away_skip.intersection(h.split('.'))
              and any(covers(h, src) for src in sources)}
print('Additional reviewed AdAway hosts:', len(away_extra))
selected.update(away_extra)

# Discover ad-specific host labels across new apps without an app allowlist.
# A suffix match alone cannot corroborate a new hostname.
app_label = re.compile(
    r'(?:ads?[-]?(?:splash|launch|startup|screen|creative|material|resources?|assets?|'
    r'static|display|render|video|images?|pic|banner|download|files?|platform|'
    r'strategy|union|sdk|sdkapi|click|delivery|serve|fetch|request|show|'
    r'cdn|service|server|proxy|expo|slot|exchange|control|monitor|player|img|bidding)|'
    r'(?:splash|launch|startup|screen|mobile|sdk|app|native|banner|video|rewarded|feed|'
    r'union|display|inapp|popup|interstitial|preload|creative|incentive|image|img|cdn|'
    r'static|appopen|media|mobi|mob|news|game|tv|web|wap|h5|ios|android|float|page|'
    r'loading|new)-?ads?|pangolin|adkwai|mobads|adsmind|adsclick|adse|adview)[0-9]*')
def eligible_app_host(h):
    labels = h.split('.')
    return (len(labels) >= 3 and len(h) <= 253 and app_label.fullmatch(labels[0])
            and not (len(labels) == 3 and labels[1] in {'co','com','org','net','gov','edu','ac','ne','or'})
            and not (set(labels) & (away_skip | {'test','staging','sandbox','dev','push','passport','im'}))
            and h not in shared_services and not covers(h, {'10010.com','10086.cn','189.cn','qznovelvod.com'})
            and safe(h))
for sample in ('splash-ad.example.com', 'ads-splash.example.cn', 'adimages.example.org'):
    if not eligible_app_host(sample):
        raise ValueError('App detection regression: ' + sample)
for sample in ('mobileads.apple.com','adimg.weixin.qq.com','adimg.kraken.com',
               'adimg.bybit.com','adimg.co.uk','api.weibo.cn','adimg.test.example.com',
               'reading-video.qznovelvod.com','adimg.10010.com','adimg.openai.com'):
    if eligible_app_host(sample):
        raise ValueError('App exclusion regression: ' + sample)
app_candidates = {h for h in candidates if eligible_app_host(h)}
app_confirmed = {h for h in app_candidates if sum(h in src for src in sources) >= 2}
app_extra = app_confirmed - selected - base
pending = app_candidates - app_confirmed - selected - base
print('App discovery: confirmed', len(app_confirmed), 'additional', len(app_extra),
      'unconfirmed (skipped)', len(pending))
print('Additional app hosts:', sorted(app_extra))
print('Unconfirmed examples:', sorted(pending)[:60])
selected.update(app_confirmed)

# Fanqie Novel / short-drama: reviewed exact ad and attribution hosts.
# References: https://github.com/abclq/home-dns-adblock/blob/main/docs/domain-list.md
# https://github.com/k6nfmm7dbr-commits/hongguo-lite
# https://clashios.app/stoverride/lodepuly_vpn_tool/DragonRead_remove_ads
fanqie_ads = set("""
dig.bdurl.net
dig.zjurl.cn
pglstatp-toutiao.com
pglstatp-toutiao-b.com
praisewindow.ugsdk.cn
log3-applog.fqnovel.com
log5-applog.fqnovel.com
rtlog3-applog.fqnovel.com
rtlog5-applog.fqnovel.com
""".split())
fanqie_content = set("""
is.snssdk.com
api3-normal-sinfonlinea.fqnovel.com
api5-normal-sinfonlinea.fqnovel.com
fqnovelvod.com
fqnovelpic.com
qznovelvod.com
bytegecko.com
douyincdn.com
v5-reading-video.qznovelvod.com
p3-novel-sign.byteimg.com
""".split())
# Keep the root of shared video/image services out of suffix rules.
# Reviewed SDK and creative-only domains, including alternate SDK hosts.
# https://github.com/abclq/home-dns-adblock/blob/main/docs/domain-list.md
# https://github.com/k6nfmm7dbr-commits/hongguo-lite
# https://github.com/zsokami/ACL4SSR/blob/main/BanProgramAD1.list
drama_suffixes = (
    'pangolin-sdk-toutiao.com', 'pangolin-sdk-toutiao-b.com',
    *(f'pangolin-sdk-toutiao{i}.com' for i in range(1, 6)),
    'pangolin-dsp-toutiao.com', 'pangolin-dsp-toutiao-b.com',
    'pglstatp-toutiao.com', 'pglstatp-toutiao-b.com',
    'adkwai.com', 'adukwai.com', 'pgdt.gtimg.cn', 'pgdt.ugdtimg.com',
    'wmzfylgdsz.com',
)
drama_hosts = {'open.e.kuaishou.com', 'open.e.kuaishou.cn', 'api.iegadp.qq.com'}
# AdGuard Home regular expressions use RE2 syntax. Restrict aliases to
# observed CDN families, and never match normal video/cover hostnames.
dns_patterns = (
    r'^v[0-9]+(-[a-z0-9]+)*-reading-ad\.qznovelvod\.com(\.([a-z0-9-]+\.)*queniubg\.com)?$',
    r'^p[0-9]+-ad-sign\.byteimg\.com(\.([a-z0-9-]+\.)*queniusy\.com)?$',
    r'^ads[0-9]+-normal(-[a-z0-9]+)?\.zijieapi\.com$',
)
private_hosts = protected | fanqie_content | shared_services
if not all(safe(d) and d not in shared_services for d in drama_suffixes):
    raise ValueError('Unsafe ad suffix')
def drama_dns(h):
    return covers(h, drama_suffixes) or any(re.search(p,h) for p in dns_patterns)
if any(drama_dns(h) for h in private_hosts):
    raise ValueError('Protected or excepted domain would be blocked')
for probe in ('v999-test-zone-reading-ad.qznovelvod.com',
              'v5-reading-ad.qznovelvod.com.230b2a2545cfa773.queniubg.com',
              'p98-ad-sign.byteimg.com', 'p3-ad-sign.byteimg.com.queniusy.com',
              'ads9-normal-lf.zijieapi.com', 'api-access.pangolin-sdk-toutiao3.com',
              'p99-be-pack-sign.pglstatp-toutiao.com', 'p66-ad.adkwai.com'):
    assert drama_dns(probe), probe
for probe in ('qznovelvod.com', 'v5-reading-video.qznovelvod.com', 'p6-novel-sign.byteimg.com',
              'api5-normal-sinfonlinea.fqnovel.com', 'api3-normal.zijieapi.com',
              'p3-ad-sign.byteimg.com.invalid', 'foo.notadkwai.com', 'gecko.snssdk.com',
              'id.kraken.com', 'bopenapi.bgwapi.io', 'api.bybit.com', 'www.kuaishou.com'):
    assert not drama_dns(probe), probe
fanqie_ads.update(drama_hosts)

# Only exact names; no shared CDN, account, device-registration or
# video-delivery suffixes. Keep the existing upstream exception checks.
selected.update(h for h in fanqie_ads if safe(h))
# Keep the previous release's exact matches for compatibility. This is not
# a gate on the full AWAvenue import below.
awa_mobile_family = re.compile(
    r'(?:adsfs(?:-sdkconfig)?\.(?:heytapimage|oppomobile)\.com|'
    r'(?:adxlog|adxstatic|brandadsstatic)\.vivo\.com\.cn|'
    r'adx-drcn\.op\.dbankcloud\.cn|'
    r'tmead(?:comm)?\.y\.qq\.com|'
    r'ykad-(?:data|gateway)\.(?:youku\.com|cp31\.ott\.cibntv\.net)|'
    r'(?:adfilter\.imtt\.qq\.com|addata\.jd\.com|adsp\.xunlei\.com|'
    r'adsmart\.konka\.com|adsmartget\.datads\.cn|'
    r'adc\.hpplay\.cn|adeng\.hpplay\.cn|adks\.hpplay\.cn|'
    r'preload-(?:click|impression)\.uve\.weibo\.com))')
def eligible_awa_host(h):
    if (not safe(h) or len(h) > 253 or h in private_hosts
            or covers(h, awa_exceptions)
            or set(h.split('.')) & (away_skip | {'test', 'staging', 'sandbox', 'dev', 'push', 'passport', 'im'})):
        return False
    if covers(h, {'10010.com', '10086.cn', '189.cn', 'qznovelvod.com'}):
        return bool(video_ads.fullmatch(h))
    if (awa_mobile_family.fullmatch(h) or cn_ad_family.fullmatch(h)
            or shared_ads.fullmatch(h) or eligible_app_host(h)):
        return True
    return (any(h in src for src in sources) and
            (bool(ad.search(h) or delivery.search(h) or mobile.search(h))
             or (len(h.split('.')) >= 3 and covers(h, networks))))

for probe in ('ads.95516.com', 'api-adservices.apple.com', 'api.openai.com',
              'apd-pcdnwxlogin.teg.tencent-cloud.net', 'adimg.test.example.com',
              'v5-reading-video.qznovelvod.com', 'api.weibo.cn', 'api5-normal-sinfonlinea.fqnovel.com'):
    assert not eligible_awa_host(probe), probe
awa_confirmed = {h for h in awa if eligible_awa_host(h)}
awa_extra = awa_confirmed - selected - base
print('AWAvenue exact hosts:', len(awa), 'selected:', len(awa_confirmed),
      'additional:', len(awa_extra))
print('AWAvenue additional exact hosts:', sorted(awa_extra))
selected.update(awa_confirmed)

# Import every unconditional source rule, without votes, ad-label tests, or
# app/network allowlists. AWAvenue uses ||host^ (host and descendants), so
# retain its suffix semantics in each client unless a protected service
# would be affected. Explicitly protect both the parent and child direction.
awa_protected = private_hosts | awa_exceptions
def awa_protection_reason(h):
    if not safe(h) or len(h) > 253:
        return 'existing protected service or invalid hostname'
    if h in awa_protected or any(covers(p, {h}) for p in awa_protected):
        return 'protected host or descendant'
    if covers(h, awa_exceptions):
        return 'upstream exception'
    if covers(h, {'10010.com', '10086.cn', '189.cn', 'qznovelvod.com'}) and not video_ads.fullmatch(h):
        return 'carrier or shared video service'
    if set(h.split('.')) & {'push', 'passport', 'im'}:
        return 'push, sign-in or messaging host'
    return ''

awa_excluded = {h: awa_protection_reason(h) for h in awa if awa_protection_reason(h)}
awa_full = awa - awa_excluded.keys()
assert len(awa_full) + len(awa_excluded) == len(awa)
assert not any(covers(p, awa_full) for p in awa_protected)
for probe in ('ads.95516.com', 'api-adservices.apple.com', 'apple.com', 'api.openai.com',
              'chatgpt.com', 'api.mch.weixin.qq.com', 'accounts.google.com',
              'api.weibo.cn', 'qznovelvod.com', 'v5-reading-video.qznovelvod.com',
              'api.statsig.com', 'statsigapi.net', 'jpush.io',
              'pkoplink.com', 'szbdyd.com', 'xycdn.com', 'log1.cmpassport.com',
              'safebrowsing.urlsec.qq.com', 'apd-pcdnwxnat.teg.tencent-cloud.net',
              'lives.l.ott.video.qq.com', 'video.dispatch.tc.qq.com'):
    assert awa_protection_reason(probe), probe
for probe in ('aaid.umeng.com', 'adsfs.oppomobile.com', 'adxstatic.vivo.com.cn',
              'applog.uc.cn', 'adfilter.imtt.qq.com'):
    assert not awa_protection_reason(probe), probe
all_suffixes = tuple(dict.fromkeys((*drama_suffixes, *sorted(awa_full))))
print('AWAvenue full import:', len(awa_full), '/', len(awa), 'excluded:', len(awa_excluded))
print('AWAvenue protected exclusions:', sorted(awa_excluded.items()))
assert all(covers(h, all_suffixes) for h in awa_full)
assert not any(covers(h, all_suffixes) for h in private_hosts)
hosts = sorted((selected | {h for h in base if safe(h)}) - fanqie_content)
if set(hosts) & fanqie_content:
    raise ValueError('Fanqie content host included')
print('Fanqie reviewed exact hosts:', len(fanqie_ads.intersection(hosts)))
if shared_services.intersection(hosts):
    raise ValueError('Shared service included: ' + str(sorted(shared_services.intersection(hosts))))
check_ai(hosts)
assert not set(hosts).intersection({'ad.abchina.com', 'adcdn.pingan.com', 'ad.10010.com',
    'api.openai.com','guzzoni.apple.com','apple-relay.apple.com','humb.apple.com',
    'challenges.cloudflare.com','api.mch.weixin.qq.com','openapi.alipay.com'})
assert not any(h.endswith('.qznovelvod.com') and not video_ads.fullmatch(h) for h in hosts)
assert not set(hosts) & {'qznovelvod.com','byteimg.com','zijieapi.com','wukong.com',
                         'www.wukong.com','snssdk.com','fqnovel.com','hongguoduanju.com'}
assert all(safe(h) for h in hosts) and 1600<len(hosts)<15000
previous = set(re.findall(r'^DOMAIN,([^,]+),REJECT$',
    Path('AdBlockLite.sgmodule').read_text(), re.M))
if len(previous.symmetric_difference(hosts)) > len(previous)*0.20:
    raise ValueError('Change exceeds 20%, review upstream lists before publication')
previous_suffixes = set(re.findall(r'^DOMAIN-SUFFIX,([^,]+),REJECT$',
    Path('AdBlockLite.sgmodule').read_text(), re.M))
if len(previous.symmetric_difference(hosts)) + len(previous_suffixes.symmetric_difference(all_suffixes)) > (len(previous) + len(previous_suffixes))*0.20:
    raise ValueError('Combined exact and suffix rule changes exceed 20%')
# A narrow substring also covers numbered CDN variants and DNS aliases.
reading_key = '-reading-ad.qznovelvod.com'
assert all(reading_key in h for h in video)
assert not any(reading_key in h for h in protected | {'v5-reading-video.qznovelvod.com','p3-novel-sign.byteimg.com'})
rules=['DOMAIN,'+h+',REJECT' for h in hosts]
# Ad asset signing hosts and aliases, separate from novel-sign content.
sign_key = '-ad-sign.byteimg.com'
assert not any(sign_key in h or reading_key in h for h in protected | fanqie_content)
assert sign_key in 'p6-ad-sign.byteimg.com' and sign_key in 'p99-ad-sign.byteimg.com'
assert sign_key not in 'p6-novel-sign.byteimg.com'
rules.extend('DOMAIN-SUFFIX,' + d + ',REJECT' for d in all_suffixes)
rules.extend('DOMAIN-KEYWORD,' + k + ',REJECT' for k in (reading_key, sign_key))
print(len(hosts), 'hosts;',len(protected),'protected entries')
icon = 'https://raw.githubusercontent.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/main/assets/adblock.png'
metadata = {'name': '综合去广告', 'desc': '精确匹配广告主机，排除已知 AI 与支付服务',
            'category': '广告拦截', 'icon': icon}
# https://github.com/app2smile/rules/blob/master/module/zhihu.sgmodule
# https://github.com/blackmatrix7/ios_rule_script/blob/master/rewrite/Stash/Advertising/Advertising.stoverride
endpoints = [
    ('api.zhihu.com', r'commercial_api/real_time_launch_v2([/?]|$)'),  # 知乎
    ('sdkapp.uve.weibo.com', r'[^?]*\?([^&]*&)*sub_ad_type=splash(&|$)'),  # 微博
    ('acs.m.taobao.com', r'gw/mtop\.alibaba\.advertisementservice\.getadv([/?]|$)'),  # 淘宝
    ('acs.m.taobao.com', r'gw/mtop\.taobao\.idle\.home\.welcome([/?]|$)'),  # 闲鱼
    ('newclient.map.baidu.com', r'client/phpui2/?\?([^&]*&)*qt=ads(&|$)'),  # 百度地图
    ('sdkapp.uve.weibo.com', r'interface/sdk/actionad\.php([?]|$)'),
]
mitm = list(dict.fromkeys(h for h, _ in endpoints))
check_ai(mitm)
assert all(safe(h) and h not in hosts for h in mitm)
patterns = ['^https://' + re.escape(h) + '/' + path for h, path in endpoints]
for pattern in patterns:
    re.compile(pattern)
metadata['desc'] = '域名拦截无需证书，五款应用接口过滤需 HTTPS 解密'
splash = ('http:\n  mitm:\n' + ''.join(f'    - {h}\n' for h in mitm)
          + '  rewrite:\n' + ''.join(f"    - '{p} - reject'\n" for p in patterns))
module = ('\n[URL Rewrite]\n' + ''.join(f'{p} - reject\n' for p in patterns)
          + '\n[MITM]\nhostname = %APPEND% ' + ', '.join(mitm) + '\n')
for stash in [True,False]:
    if stash:
        header = ''.join(f'{k}: {v}\n' for k,v in metadata.items()) + splash + 'rules:\n'
    else:
        header = ''.join(f'#!{k}={v}\n' for k,v in metadata.items()) + '\n[Rule]\n'
    ext='stoverride' if stash else 'sgmodule'
    Path('AdBlockLite.'+ext).write_text(header+'# Sources and licenses: https://github.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/tree/main/notices\n'+''.join(('  - ' if stash else '')+r+'\n' for r in rules)
        + ('' if stash else module))

# AdGuard Home treats bare domains as exact matches, excluding subdomains.
Path('AdGuardHome.txt').write_text(
    '! Title: 综合去广告 (AdGuard Home)\n'
    '! Sources and licenses: https://github.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/tree/main#来源与许可\n'
    + '\n'.join(hosts) + '\n'
    + ''.join('||'+d+'^\n' for d in all_suffixes)
    + ''.join('/'+p+'/\n' for p in dns_patterns), encoding='utf-8')
