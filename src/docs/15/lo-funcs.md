---
title: "35.4. Fonctions du côté serveur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="largeobjects.html">Large Objects</a></span> » <span class="breadcrumb-node">Fonctions du côté serveur</span><div class="supported-versions">Supported Versions: <a href="../18/lo-funcs.html">18</a> / <a href="../17/lo-funcs.html">17</a> / <a href="../16/lo-funcs.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="lo-interfaces.html" title="35.3. Interfaces client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 35.3. Interfaces client</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="largeobjects.html" title="Chapitre 35. Large Objects"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/lo-funcs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="lo-examplesect.html" title="35.5. Programme d&#x27;exemple">35.5. Programme d&#x27;exemple <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 35\.4\. Fonctions du côté serveur { id="LO-FUNCS" }

<div class="pgContent"><p>
   Les fonctions côté serveur conçues pour la manipulation des « Large
   Objects » en SQL sont listées dans <a class="xref" href="lo-funcs.html#LO-FUNCS-TABLE" title="Tableau 35.1. Fonctions SQL orientées « Large Object »">Tableau 35.1</a>.
  </p><div class="table" id="LO-FUNCS-TABLE"><p class="title"><strong>Tableau 35.1. Fonctions SQL orientées « Large Object »</strong></p><div class="table-contents"><table class="table" summary="Fonctions SQL orientées « Large Object »" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.7.4.9.3.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">lo_from_bytea</code> ( <em class="parameter"><code>loid</code></em> <code class="type">oid</code>, <em class="parameter"><code>data</code></em> <code class="type">bytea</code> )
        → <code class="returnvalue">oid</code>
       </p>
       <p>
        Crée un « Large Object » et stocke des
        <em class="parameter"><code>data</code></em> dedans. Si le paramètre
        <em class="parameter"><code>loid</code></em> est zéro, alors le système va choisir un
        OID libre, sinon cet OID est utilisé (avec une erreur s'il existe
        déjà un « Large Object » sur cet OID). En cas de succès,
        l'OID du « Large Object » est renvoyé.
       </p>
       <p>
        <code class="literal">lo_from_bytea(0, '\xffffff00')</code>
        → <code class="returnvalue">24528</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.7.4.9.3.2.2.2.1.1.1" class="indexterm"></a>
        <code class="function">lo_put</code> ( <em class="parameter"><code>loid</code></em> <code class="type">oid</code>, <em class="parameter"><code>offset</code></em> <code class="type">bigint</code>, <em class="parameter"><code>data</code></em> <code class="type">bytea</code> )
        → <code class="returnvalue">void</code>
       </p>
       <p>
        Écrit <em class="parameter"><code>data</code></em> en commençant au décalage donné à
        l'intérieur du « Large Object », ce dernier étant agrandi
        si nécessaire.
       </p>
       <p>
        <code class="literal">lo_put(24528, 1, '\xaa')</code>
        → <code class="returnvalue"></code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.7.4.9.3.2.2.3.1.1.1" class="indexterm"></a>
        <code class="function">lo_get</code> ( <em class="parameter"><code>loid</code></em> <code class="type">oid</code> [<span class="optional">, <em class="parameter"><code>offset</code></em> <code class="type">bigint</code>, <em class="parameter"><code>length</code></em> <code class="type">integer</code> </span>] )
        → <code class="returnvalue">bytea</code>
       </p>
       <p>
        Extrait le contenu du « Large Object », ou une sous-chaîne
        de celui-ci.
       </p>
       <p>
        <code class="literal">lo_get(24528, 0, 3)</code>
        → <code class="returnvalue">\xffaaff</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Il existe d'autres fonctions côté serveur correspondant à chacune des
   fonctions côté client décrites précédemment. En fait, la plupart des
   fonctions côté client sont simplement des interfaces vers l'équivalent
   côté serveur. Celles qu'il est possible d'appeler via des commandes SQL
   sont
   <code class="function">lo_creat</code><a id="id-1.7.4.9.4.2" class="indexterm"></a>,
   <code class="function">lo_create</code>,
   <code class="function">lo_create</code><a id="id-1.7.4.9.4.5" class="indexterm"></a>,
   <code class="function">lo_unlink</code><a id="id-1.7.4.9.4.7" class="indexterm"></a>,
   <code class="function">lo_import</code><a id="id-1.7.4.9.4.9" class="indexterm"></a>
   et
   <code class="function">lo_export</code><a id="id-1.7.4.9.4.11" class="indexterm"></a>.
   Voici des exemples de leur utilisation :
   </p></div>

```sql
CREATE TABLE image (
    nom             text,
    donnees         oid
);

SELECT lo_creat(-1);       -- renvoie l'OID du nouveau Large Object

SELECT lo_create(43213);   -- tente de créer le Large Object d'OID 43213

SELECT lo_unlink(173454);  -- supprime le Large Object d'OID 173454

INSERT INTO image (nom, donnees)
    VALUES ('superbe image', lo_import('/etc/motd'));

INSERT INTO image (nom, donnees)  -- identique à ci-dessus, mais précise l'OID à utiliser
    VALUES ('superbe image', lo_import('/etc/motd', 68583));

SELECT lo_export(image.donnees, '/tmp/motd') FROM image
    WHERE nom = 'superbe image';
   
```

<div class="pgContent"><p>
  </p><p>
   Les fonctions <code class="function">lo_import</code> et
   <code class="function">lo_export</code> côté serveur se comportent considérablement
   différemment de leurs analogues côté client. Ces deux fonctions lisent et
   écrivent des fichiers dans le système de fichiers du serveur en utilisant
   les droits du propriétaire du serveur de base de données. Du coup, par
   défaut, leur utilisation est restreinte aux superutilisateurs PostgreSQL.
   Au contraire des fonctions côté serveur, les fonctions d'import et
   d'export côté client lisent et écrivent des fichiers dans le système de
   fichiers du client en utilisant les droits du programme client. Les
   fonctions côté client ne nécessitent pas de droits particuliers sur la
   base, sauf celui de lire et écrire le « Large Object » en
   question.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Il est possible de donner le droit d'utiliser les fonctions serveurs
    <code class="function">lo_import</code> et <code class="function">lo_export</code> à des
    utilisateurs standards avec l'instruction <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle" id="SQL-GRANT-TITLE">GRANT</span></a>
    mais les implications sur la sécurité doivent être appréhendées avec
    attention. Un utilisateur mal intentionné avec de tels droits pourrait
    facilement les utiliser pour devenir superutilisateur (par exemple en
    réécrivant les fichiers de configuration du serveur) ou pourrait attaquer
    le reste du système de fichiers du serveur, sans avoir à se soucier
    d'obtenir les droits de superutilisateur de la base de données.
    <span class="emphasis"><em>L'accès aux rôles ayant de tels droits doit de ce fait être
    gardé très précautionneusement, tout comme l'accès aux rôles
    superutilisateur.</em></span> Néanmoins, si l'utilisation des fonctions
    serveurs <code class="function">lo_import</code> et <code class="function">lo_export</code>
    sont nécessaires pour certaines tâches de routine, il est plus sûr
    d'utiliser un rôle avec ces droits qu'un rôle avec les droits complets du
    superutilisateur car cela aide à réduire le risque de dommages au niveau
    des erreurs accidentelles.
   </p></div><p>
   Les fonctionnalités de <code class="function">lo_read</code> et
   <code class="function">lo_write</code> sont aussi disponibles via des appels côté
   serveur mais les noms des fonctions diffèrent des interfaces côté client
   du fait qu'elles ne possèdent pas de tiret bas. Vous devez appeler ces
   fonctions avec <code class="function">loread</code> et
   <code class="function">lowrite</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="lo-interfaces.html" title="35.3. Interfaces client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 35.3. Interfaces client</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="largeobjects.html" title="Chapitre 35. Large Objects"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/lo-funcs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="lo-examplesect.html" title="35.5. Programme d&#x27;exemple">35.5. Programme d&#x27;exemple <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/lo-funcs.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/lobj.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
