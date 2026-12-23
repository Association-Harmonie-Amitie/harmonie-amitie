# Conseillers d'honneur et conseillers / 荣誉顾问与顾问 (page gouvernance, six langues)
# Rien n'est affiché tant que ADVISERS est vide. / ADVISERS 为空时，页面不显示本栏目。
# N'ajouter une personne qu'avec sa lettre signée, et seulement les éléments cochés « Oui ».
# 只有收到签字的顾问书后才能添加，并且只填写本人勾选"同意"的内容。
# Entry: dict(kind='honneur'|'conseiller', name='...', title={'fr':..,'zh':..}, bio={'fr':..}, url='https://...' or None)
# Option role={'fr':"Conseillère d'honneur", 'es':..., 'ru':..., 'ar':...} : forme féminine / 女性称谓（法、西、俄、阿语）
import html

ADVISERS=[]

TXT={
 'fr':dict(h="Conseillers d'honneur et conseillers", p="Ils apportent bénévolement à l'association leur expérience et leurs avis.",
   honneur="Conseiller d'honneur", conseiller="Conseiller", site="Voir le site", note="Les sites liés sont indépendants de l'association."),
 'zh':dict(h="荣誉顾问与顾问", p="他们以志愿者身份，为协会贡献经验、提供建议。",
   honneur="荣誉顾问", conseiller="顾问", site="访问网站", note="所链接的网站均独立于本协会。"),
 'en':dict(h="Honorary advisers and advisers", p="They volunteer their experience and advice to the association.",
   honneur="Honorary adviser", conseiller="Adviser", site="Visit website", note="Linked websites are independent of the association."),
 'es':dict(h="Consejeros de honor y consejeros", p="Aportan de forma voluntaria su experiencia y sus consejos a la asociación.",
   honneur="Consejero de honor", conseiller="Consejero", site="Visitar el sitio", note="Los sitios enlazados son independientes de la asociación."),
 'ru':dict(h="Почётные советники и советники", p="Они на добровольных началах делятся с ассоциацией опытом и советами.",
   honneur="Почётный советник", conseiller="Советник", site="Перейти на сайт", note="Сайты по ссылкам не зависят от ассоциации."),
 'ar':dict(h="المستشارون الفخريون والمستشارون", p="يقدّمون للجمعية خبرتهم ومشورتهم تطوعًا.",
   honneur="مستشار فخري", conseiller="مستشار", site="زيارة الموقع", note="المواقع المرتبطة مستقلة عن الجمعية."),
}

def section(l, advisers=None):
    """HTML of the advisers section in language l; '' when there is nobody to show."""
    people=ADVISERS if advisers is None else advisers
    if not people: return ''
    t=TXT[l]; e=html.escape
    pick=lambda d: (d or {}).get(l) or (d or {}).get('fr','')
    cards=''
    for x in sorted(people,key=lambda x: x['kind']!='honneur'):  # honorary advisers first, then order of the list
        role=(pick(x.get('role')) or t[x['kind']])+(' · '+pick(x.get('title')) if pick(x.get('title')) else '')
        bio=f'<p>{e(pick(x.get("bio")))}</p>' if pick(x.get('bio')) else ''
        link=(f'<p><a href="{e(x["url"],quote=True)}" target="_blank" rel="noopener" aria-label="{t["site"]} – {e(x["name"],quote=True)}">'
              f'{t["site"]}</a></p>') if x.get('url') else ''
        cards+=f'<div class="person"><h3><bdi>{e(x["name"])}</bdi></h3><p class="role">{e(role)}</p>{bio}{link}</div>\n'
    note=f'<p class="asof">{t["note"]}</p>' if any(x.get('url') for x in people) else ''
    return f'''
<section id="conseillers"><div class="in">
  <h2>{t['h']}</h2>
  <p class="sub">{t['p']}</p>
  <div class="people" style="margin-top:1.5rem">
{cards}  </div>
  {note}
</div></section>'''
