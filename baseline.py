from pathlib import Path
import csv,json,math
BASE=Path(__file__).resolve().parent
def load(name):
 with (BASE/'data'/name).open(newline='') as f:return list(csv.DictReader(f))
def save(name,rows):
 with (BASE/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

from collections import defaultdict
rows=load('ratings.csv');train=[r for r in rows if r['split']=='train'];global_mean=sum(float(r['rating']) for r in train)/len(train);items=defaultdict(list)
for r in train:items[r['movie_id']].append(float(r['rating']))
def predict(mid):return (sum(items[mid])+5*global_mean)/(len(items[mid])+5)
pred=[dict(user_id=r['user_id'],movie_id=r['movie_id'],split=r['split'],predicted_rating=predict(r['movie_id'])) for r in rows if r['split']!='train'];save('predictions.csv',pred);metrics={}
for s in ['validation','test']:
 e=[predict(r['movie_id'])-float(r['rating']) for r in rows if r['split']==s];metrics[s]={'mae':sum(map(abs,e))/len(e),'rmse':math.sqrt(sum(x*x for x in e)/len(e))}
(BASE/'metrics.json').write_text(json.dumps(metrics,indent=2));print('Saved predictions.csv and metrics.json')
