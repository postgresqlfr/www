---
title: "3.3. Clés étrangères"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-advanced.html">Fonctionnalités avancées</a></span> » <span class="breadcrumb-node">Clés étrangères</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-fk.html">18</a> / <a href="../17/tutorial-fk.html">17</a> / <a href="../16/tutorial-fk.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-views.html" title="3.2. Vues">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-advanced.html" title="Chapitre 3. Fonctionnalités avancées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-transactions.html" title="3.4. Transactions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">3.2. Vues </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 3.4. Transactions</td></tr></table></div></div>

## 3\.3\. Clés étrangères { id="TUTORIAL-FK" }

<div class="pgContent"><a id="id-1.4.5.4.2" class="indexterm"></a><a id="id-1.4.5.4.3" class="indexterm"></a><p>
    Soit les tables <code class="classname">temps</code> et
    <code class="classname">villes</code> définies dans le <a class="xref" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Chapitre 2</a>. Il s'agit maintenant de s'assurer que personne
    n'insère de ligne dans la table <code class="classname">temps</code> qui ne
    corresponde à une entrée dans la table <code class="classname">villes</code>. On
    appelle cela maintenir l'<em class="firstterm">intégrité référentielle</em> des
    données. Dans les systèmes de bases de données simplistes, lorsque
    c'est possible, cela est parfois obtenu par la vérification préalable de
    l'existence d'un enregistrement correspondant dans la table
    <code class="classname">villes</code>, puis par l'insertion, ou l'interdiction, du
    nouvel enregistrement dans <code class="classname">temps</code>. Puisque cette
    approche, peu pratique, présente un certain nombre d'inconvénients,
    <span class="productname">PostgreSQL</span> peut se charger du maintien de
    l'<em class="firstterm">intégrité référentielle</em>.
   </p><p>
    La nouvelle déclaration des tables ressemble alors à ceci :

</p><pre class="programlisting">CREATE TABLE villes (
	nom       varchar(80) primary key,
	emplacement point
);

CREATE TABLE temps (
	ville      varchar(80) references villes(nom),
	t_haute    int,
	t_basse    int,
	prcp       real,
	date       date
);</pre><p>

    Lors d'une tentative d'insertion d'enregistrement non valide :

</p><pre class="programlisting">INSERT INTO temps VALUES ('Berkeley', 45, 53, 0.0, '1994-11-28');</pre><p>

</p><pre class="screen">ERROR:  insert or update on table "temps" violates foreign key constraint "temps_ville_fkey"
DETAIL: Key (ville)=(a) is not present in table "villes".</pre><p>
   </p><p>
    Le comportement des clés étrangères peut être adapté très finement à une
    application particulière. Ce tutoriel ne va pas plus loin que cet exemple
    simple. De plus amples informations sont accessibles dans le <a class="xref" href="ddl.html" title="Chapitre 5. Définition des données">Chapitre 5</a>. Une utilisation efficace des clés étrangères améliore la
    qualité des applications accédant aux bases de données. Il est donc
    fortement conseillé d'apprendre à les utiliser.
   </p></div>
