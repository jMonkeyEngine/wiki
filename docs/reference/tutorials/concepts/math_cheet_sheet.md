# Math Cheat Sheet

## Formulas

!!! note
    Typically you have to string these formulas together. Look in the table for what you want, and what you have. If the two are not the same line, than you need conversion steps inbetween. E.g. if you have an angle in degrees, but the formula expects radians: 1) convert degrees to radians, 2) use the radians formula on the result.

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>I have…</th>
<th>I want…</th>
<th>Formula</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>normalized direction and length<br />
n1,d1</p></td>
<td><p>a vector that goes that far in that direction<br />
new direction vector v0</p></td>
<td><p>v0 = n1.mult(d1)</p></td>
</tr>
<tr class="even">
<td><p>point and direction vector<br />
p1,v1</p></td>
<td><p>to move the point<br />
new point p0</p></td>
<td><p>p0 = p1.add(v1)</p></td>
</tr>
<tr class="odd">
<td><p>direction, position and distance<br />
v1,p1,dist</p></td>
<td><p>Position at distance<br />
p2</p></td>
<td><p>v1.normalizeLocal()<br />
scaledDir = v1.mult(dist)<br />
p2 = p1.add(scaledDir)</p></td>
</tr>
<tr class="even">
<td><p>two direction vectors or normals<br />
v1,v2</p></td>
<td><p>to combine both directions<br />
new direction vector v0</p></td>
<td><p>v0 = v1.add(v2)</p></td>
</tr>
<tr class="odd">
<td><p>two points<br />
p1, p2</p></td>
<td><p>distance between two points<br />
new scalar d0</p></td>
<td><p>d0 = p1.subtract(p2).length()<br />
d0 = p1.distance(p2)</p></td>
</tr>
<tr class="even">
<td><p>two points<br />
p1, p2</p></td>
<td><p>the direction from p2 to p1<br />
new direction vector v0</p></td>
<td><p>v0 = p1.subtract(p2)</p></td>
</tr>
<tr class="odd">
<td><p>two points, a fraction<br />
p1, p2, h=0.5f</p></td>
<td><p>the point “halfway” (h=0.5f) between the two points<br />
new interpolated point p0</p></td>
<td><p>p0 = FastMath.interpolateLinear(h,p1,p2)</p></td>
</tr>
<tr class="even">
<td><p>a direction vector, an up vector<br />
v, up</p></td>
<td><p>A rotation around this up axis towards this direction<br />
new Quaternion q</p></td>
<td><p>Quaternion q = new Quaternion();<br />
q.lookAt(v,up)</p></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>I have…</th>
<th>I want…</th>
<th>Formula</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>angle in degrees<br />
a</p></td>
<td><p>to convert angle a from degrees to radians<br />
new float angle phi</p></td>
<td><p>phi = a / 180 * FastMath.PI;<br />
OR<br />
phi=a.mult(FastMath.DEG_TO_RAD);</p></td>
</tr>
<tr class="even">
<td><p>angle in radians<br />
phi</p></td>
<td><p>to convert angle phi from radians to degrees<br />
new float angle a</p></td>
<td><p>a = phi * 180 / FastMath.PI</p></td>
</tr>
<tr class="odd">
<td><p>radian angle and x axis<br />
phi, x</p></td>
<td><p>to rotate around x axis<br />
new quaternion q0</p></td>
<td><p>q0.fromAngleAxis( phi, Vector3f.UNIT_X )</p></td>
</tr>
<tr class="even">
<td><p>radian angle and y axis<br />
phi, y</p></td>
<td><p>to rotate around y axis<br />
new quaternion q0</p></td>
<td><p>q0.fromAngleAxis( phi, Vector3f.UNIT_Y )</p></td>
</tr>
<tr class="odd">
<td><p>radian angle and z axis<br />
phi, z</p></td>
<td><p>to rotate around z axis<br />
new quaternion q0</p></td>
<td><p>q0.fromAngleAxis( phi, Vector3f.UNIT_Z )</p></td>
</tr>
<tr class="even">
<td><p>several quaternions<br />
q1, q2, q3</p></td>
<td><p>to combine rotations, in that order<br />
new quaternion q0</p></td>
<td><p>q0 = q1.mult(q2).mult(q3)</p></td>
</tr>
<tr class="odd">
<td><p>point and quaternion<br />
p1, q1</p></td>
<td><p>to rotate the point around origin<br />
new point p0</p></td>
<td><p>p0 = q1.mult(p1)</p></td>
</tr>
<tr class="even">
<td><p>angle in radians and radius<br />
phi,r</p></td>
<td><p>to arrange or move objects horizontally in a circle (with y=0)<br />
x and z coordinates</p></td>
<td><p>float x = FastMath.cos(phi)*r;<br />
float z = FastMath.sin(phi)*r;</p></td>
</tr>
</tbody>
</table>

## Local vs Non-local methods?

- Non-local method creates new object as return value, v remains unchanged.  
  `v2 = v.mult(); v2 = v.add(); v2 = v.subtract();` etc

- Local method changes v directly!  
  `v.multLocal(); v.addLocal(); v.subtractLocal();` etc
