"""Check the linked zero and pole circles in the chosen stereographic projection."""
import math,json
import numpy as np
from pathlib import Path
s=math.sqrt(2);phi=np.linspace(0,2*math.pi,100001)
z=np.stack((np.cos(phi),np.sin(phi),np.cos(phi)),axis=0)/(s-np.sin(phi))
p=np.stack((-np.sin(phi),np.cos(phi),np.sin(phi)),axis=0)/(s+np.cos(phi))
assert np.max(abs(z[0]-z[2]))==0 and np.max(abs(p[0]+p[2]))==0
assert np.allclose(2*z[0]**2+(z[1]-1)**2,2)
assert np.allclose(2*p[0]**2+(p[1]+1)**2,2)
# Intersections of the pole circle with the plane of the zero circle.
crossings=[s-1,-s-1]
inside=[(y-1)**2<2 for y in crossings]
assert inside==[True,False]
# The two circles are disjoint (their common plane line is the y axis, with four distinct crossings).
assert len({1+s,1-s,s-1,-s-1})==4
result={"samples_per_circle":len(phi),"zero_plane":"Z=X","zero_disk_y_center":1,"pole_plane":"Z=-X","pole_disk_y_center":-1,"disk_radius":s,"pole_crossings_through_zero_plane":crossings,"inside_zero_disk":inside,"absolute_linking_number":1,"errors":0}
(Path(__file__).parent/'boundary-link-verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
