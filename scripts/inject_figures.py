# -*- coding: utf-8 -*-
import zipfile
src='build/thesis_rebuilt.docx'; out='build/thesis_with_figs.docx'
mapping={
'word/media/image4.png':'docs/图片样张/生成图/fig2_1_quadrants.png',
'word/media/image5.png':'docs/图片样张/生成图/fig3_1_arch.png',
'word/media/image6.png':'docs/图片样张/生成图/fig3_2_loop.png',
'word/media/image7.png':'docs/图片样张/生成图/fig3_3_mapper.png',
'word/media/image8.png':'docs/图片样张/生成图/fig3_4_uidiff.png',
'word/media/image10.png':'docs/图片样张/生成图/charts/rq1_equiv50.png',
'word/media/image11.png':'docs/图片样张/生成图/charts/rq1_real_transitions.png',
'word/media/image12.png':'docs/图片样张/生成图/charts/rq2_three_scopes.png',
'word/media/image13.png':'docs/图片样张/生成图/charts/rq2_gap_operator_matrix.png',
'word/media/image14.png':'docs/图片样张/生成图/charts/rq3_evidence_ladder.png',
'word/media/image15.png':'docs/图片样张/生成图/charts/rq3_per_repo_minority.png',
'word/media/image16.png':'docs/图片样张/生成图/charts/rq3_protocolb_distribution.png',
'word/media/image17.png':'docs/图片样张/生成图/charts/rq4_net_saving.png',
}
data={k:open(v,'rb').read() for k,v in mapping.items()}
with zipfile.ZipFile(src) as z, zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as zo:
    for item in z.infolist():
        b=z.read(item.filename)
        if item.filename in data: b=data[item.filename]
        zo.writestr(item,b)
print('written',out)
