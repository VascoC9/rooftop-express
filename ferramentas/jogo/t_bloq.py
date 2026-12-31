exec(open('k.py').read())
import json as J
CALLS=[];MUT=['Bruto99'];n0=net
def net(route):
    u=route.request.url.split('/')[-1].split('?')[0];f=lambda x:route.fulfill(status=200,content_type='application/json',body=J.dumps(x))
    if u=='board':return f(dict(total=3,rows=[dict(pos=1,nick='Bia "x"<b>',cc='FR',points=300,me=False),dict(pos=2,nick='Rita',cc='PT',points=200,me=False),dict(pos=3,nick='Eu',cc='PT',points=90,me=True)]))
    if u=='muted':return f(MUT)
    if u in('mute','report'):
        d=route.request.post_data_json;CALLS.append((u,d))
        if d.get('yes') is False:MUT.remove(d['nm'])
        return f('ok')
    n0(route)
for l in('pt','fr','ja'):
    g=novo(375,667,l);g.wait_for_timeout(300);g.evaluate("EV(\"view='top';home()\")");g.wait_for_timeout(500)
    if l=='pt':foto(g,375,667)
    g.locator('#bl li').nth(0).click();g.wait_for_timeout(300);foto(g,375,667)
    if l=='pt':
        g.click('#or');g.wait_for_timeout(300);foto(g,375,667);g.click('#nx');g.locator('#bl li').nth(2).click();print('eu nao abre',g.is_hidden('#crd'))
        g.evaluate("EV(\"view='fri';home()\")");g.wait_for_timeout(500);g.locator('#mtd').scroll_into_view_if_needed();foto(g,375,667);g.click('#mtd button');g.wait_for_timeout(300);print('lista vazia',g.inner_text('#mtd')=='')
print(CALLS);o=Image.new('RGB',(sum(m.width+8 for m in O),640));x=0
for m_ in O:o.paste(m_,(x,0));x+=m_.width+8
o.save('m.png');b.close();p.stop()
