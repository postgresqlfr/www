---
title: "43.13. Portage d'Oracle PL/SQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Portage d'<span class="productname">Oracle</span> PL/SQL</span><div class="supported-versions">Supported Versions: <a href="../18/plpgsql-porting.html">18</a> / <a href="../17/plpgsql-porting.html">17</a> / <strong>16</strong> / <a href="../15/plpgsql-porting.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plpgsql-development-tips.html" title="43.12. Astuces pour développer en PL/pgSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 43.12. Astuces pour développer en PL/pgSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/plpgsql-porting.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Chapitre 44. PL/Tcl  --  Langage de procédures Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 43\.13\. Portage d'<span class="productname">Oracle</span> PL/SQL { id="PLPGSQL-PORTING" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpgsql-porting.html#PLPGSQL-PORTING-EXAMPLES">43.13.1. Exemples de portages</a></span></dt><dt><span class="sect2"><a href="plpgsql-porting.html#PLPGSQL-PORTING-OTHER">43.13.2. Autres choses à surveiller</a></span></dt><dt><span class="sect2"><a href="plpgsql-porting.html#PLPGSQL-PORTING-APPENDIX">43.13.3. Annexe</a></span></dt></dl></div><a id="id-1.8.8.15.2" class="indexterm"></a><a id="id-1.8.8.15.3" class="indexterm"></a><p>
  Cette section explicite les différences entre le <span class="application">PL/pgSQL</span>
  de <span class="productname">PostgreSQL</span> et le langage <span class="application">PL/SQL</span>
  d'Oracle, afin d'aider les développeurs qui portent des applications d'<span class="trademark">Oracle</span>® vers <span class="productname">PostgreSQL</span>.
 </p><p>
  <span class="application">PL/pgSQL</span> est similaire à PL/SQL sur de nombreux aspects.
  C'est un langage itératif structuré en blocs et toutes les variables doivent
  être déclarées. Les affectations, boucles, conditionnelles sont similaires. Les
  principales différences que vous devez garder à l'esprit quand vous portez de
  <span class="application">PL/SQL</span> vers <span class="application">PL/pgSQL</span> sont:

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Si un nom utilisé dans une commande SQL peut être soit un nom de colonne
     d'une table utilisé dans la commande soit une référence à une variable
     de la fonction, <span class="application">PL/SQL</span> le traite comme un nom
     de colonne. Par défaut, <span class="application">PL/pgSQL</span> renverra une
     erreur se plaignant que le nom est ambigu. Vous pouvez indiquer
     <code class="literal">plpgsql.variable_conflict</code> =
     <code class="literal">use_column</code>, pour changer ce comportement et
     correspondre à <span class="application">PL/SQL</span>, comme expliqué dans
     <a class="xref" href="plpgsql-implementation.html#PLPGSQL-VAR-SUBST" title="43.11.1. Substitution de variables">Section 43.11.1</a>. Il est préféreable d'éviter de tels
     ambigüités des le début mais si vous devez migrer une grande quantité de
     code qui dépend de ce comportement, paramétrer
     <code class="literal">variable_conflict</code> peut s'avérer être la meilleure
     solution.
    </p></li><li class="listitem"><p>
     Dans <span class="productname">PostgreSQL</span>, le corps de la fonction doit être
     écrit comme une chaîne litérale. Du coup, vous avez besoin d'utiliser
     les guillemets dollar ou l'échappement des simples guillemets dans le
     corps de la fonction. Voir la <a class="xref" href="plpgsql-development-tips.html#PLPGSQL-QUOTE-TIPS" title="43.12.1. Utilisation des guillemets simples (quotes)">Section 43.12.1</a>.
    </p></li><li class="listitem"><p>
     Les noms de type de données ont besoin d'une conversion. Par exemple, les
     valeurs de type chaîne de caractères sont souvent déclarées de type
     <code class="type">varchar2</code>, qui n'est pas un type standard. Avec
     <span class="productname">PostgreSQL</span>, utilisez à la place le type
     <code class="type">varchar</code> ou <code class="type">text</code>. De la même façon, remplacez le
     type <code class="type">number</code> avec <code class="type">numeric</code>, ou utilisez un autre
     type de données numériques s'il en existe un plus approprié.
    </p></li><li class="listitem"><p>
     À la place des packages, utilisez des schémas pour organiser vos fonctions en
     groupes.
    </p></li><li class="listitem"><p>
     Comme il n'y a pas de paquetages, il n'y a pas non plus de variables
     au niveau paquetage. Ceci est un peu ennuyant. Vous pourriez être capable
     de conserver un état par session dans les tables temporaires à la place.
    </p></li><li class="listitem"><p>
     Les boucles <code class="command">FOR</code> d'entiers en ordre inverse
     (<code class="literal">REVERSE</code>) fonctionnent différemment ;
     <span class="application">PL/SQL</span> compte du second numéro jusqu'au
     premier alors que <span class="application">PL/pgSQL</span> compte du
     premier jusqu'au second, ceci réclamant que les limites de la
     boucle soient échangées lors du portage. Cette incompatibilité
     est malheureuse mais a peu de chance d'être changée. (Voir <a class="xref" href="plpgsql-control-structures.html#PLPGSQL-INTEGER-FOR" title="43.6.5.5. FOR (variante avec entier)">Section 43.6.5.5</a>.)
    </p></li><li class="listitem"><p>
     Les boucles <code class="command">FOR</code> sur des requêtes (autres que des
     curseurs) fonctionnent aussi différemment : la variable cible doit
     avoir été déclarée alors que <span class="application">PL/SQL</span> les déclare
     toujours implicitement. Un avantage de ceci est que les valeurs des
     variables sont toujours accessibles à la sortie de la boucle.
    </p></li><li class="listitem"><p>
     Il existe plusieurs différences de notation pour l'utilisation des
     variables curseurs.
    </p></li></ul></div><p>
 </p></div>

### 43\.13\.1\. Exemples de portages { id="PLPGSQL-PORTING-EXAMPLES" }

<div class="pgContent"><p>
   L'<a class="xref" href="plpgsql-porting.html#PGSQL-PORTING-EX1" title="Exemple 43.9. Portage d'une fonction simple de PL/SQL vers PL/pgSQL">Exemple 43.9</a> montre comment porter une simple fonction
   de <span class="application">PL/SQL</span> vers <span class="application">PL/pgSQL</span>.
  </p><div class="example" id="PGSQL-PORTING-EX1"><p class="title"><strong>Exemple 43.9. Portage d'une fonction simple de <span class="application">PL/SQL</span> vers <span class="application">PL/pgSQL</span></strong></p><div class="example-contents"><p>
    Voici une fonction en <span class="application">PL/SQL</span>
    <span class="productname">Oracle</span> :
    </p><pre class="programlisting">CREATE OR REPLACE FUNCTION cs_fmt_browser_version(v_name varchar2, v_version varchar2)
RETURN varchar2 IS
BEGIN
    IF v_version IS NULL THEN
        RETURN v_name;
    END IF;
    RETURN v_name || '/' || v_version;
END;
/
show errors;
    </pre><p>
   </p><p>
    Parcourons cette fonction et voyons les différences avec
    <span class="application">PL/pgSQL</span> :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Le nom du type <code class="type">varchar2</code> a dû être changé en
       <code class="type">varchar</code> ou <code class="type">text</code>. Dans les exemples de cette
       section, nous utiliserons <code class="type">varchar</code> mais <code class="type">text</code>
       est souvent un meilleur choix si nous n'avons pas besoin de limite
       spécifique de taille.
      </p></li><li class="listitem"><p>
       Le mot clé <code class="literal">RETURN</code> dans le prototype de la fonction (pas dans
       le corps de la fonction) devient <code class="literal">RETURNS</code> dans PostgreSQL.
       De plus, <code class="literal">IS</code> devient <code class="literal">AS</code> et vous avez besoin d'ajouter
       une clause <code class="literal">LANGUAGE</code> parce que <span class="application">PL/pgSQL</span> n'est pas
       le seul langage de procédures disponible.
      </p></li><li class="listitem"><p>
       Dans <span class="productname">PostgreSQL</span>, le corps de la fonction est
       considéré comme une chaîne littérale, donc vous avez besoin d'utiliser
       les guillemets simples ou les guillemets dollar tout autour. Ceci se
       substitue au <code class="literal">/</code> de fin dans l'approche d'Oracle.
      </p></li><li class="listitem"><p>
       La commande <code class="literal">show errors</code> n'existe pas dans
       <span class="productname">PostgreSQL</span> et n'est pas nécessaire car les erreurs
       sont rapportées automatiquement.
      </p></li></ul></div><p>
   </p><p>
    Voici de quoi aurait l'air cette fonction portée sous
    <span class="productname">PostgreSQL</span> :

    </p><pre class="programlisting">CREATE OR REPLACE FUNCTION cs_fmt_browser_version(v_name varchar, v_version varchar)
RETURNS varchar AS $$
BEGIN
    IF v_version IS NULL THEN
        return v_name;
    END IF;
    RETURN v_name || '/' || v_version;
END;
$$ LANGUAGE plpgsql;
    </pre><p>
   </p></div></div><br class="example-break" /><p>
   L'<a class="xref" href="plpgsql-porting.html#PLPGSQL-PORTING-EX2" title="Exemple 43.10. Portage d'une fonction qui crée une autre fonction de PL/SQL vers PL/pgSQL">Exemple 43.10</a> montre comment porter une fonction qui crée une
   autre fonction et comment gérer les problèmes de guillemets résultants.
  </p><div class="example" id="PLPGSQL-PORTING-EX2"><p class="title"><strong>Exemple 43.10. Portage d'une fonction qui crée une autre fonction de <span class="application">PL/SQL</span> vers <span class="application">PL/pgSQL</span></strong></p><div class="example-contents"><p>
    La procédure suivante récupère des lignes d'une instruction <code class="command">SELECT</code>
    et construit une grande fonction dont les résultats sont dans une instruction
    <code class="literal">IF</code> pour favoriser l'efficacité.
   </p><p>
    Voici la version Oracle :
    </p><pre class="programlisting">CREATE OR REPLACE PROCEDURE cs_update_referrer_type_proc IS
    referrer_keys CURSOR IS
        SELECT * FROM cs_referrer_keys
	ORDER BY try_order;

    func_cmd VARCHAR(4000);
BEGIN
    func_cmd := 'CREATE OR REPLACE FUNCTION cs_find_referrer_type(v_host IN VARCHAR2,
                 v_domain IN VARCHAR2, v_url IN VARCHAR2) RETURN VARCHAR2 IS BEGIN';

    FOR referrer_key IN referrer_keys LOOP
        func_cmd := func_cmd ||
        ' IF v_' || referrer_key.kind
	|| ' LIKE ''' || referrer_key.key_string
	|| ''' THEN RETURN ''' || referrer_key.referrer_type
	|| '''; END IF;';
    END LOOP;

    func_cmd := func_cmd || ' RETURN NULL; END;';

    EXECUTE IMMEDIATE func_cmd;
END;
/
show errors;
    </pre><p>
   </p><p>
    Voici comment la fonction serait dans <span class="productname">PostgreSQL</span> :

    </p><pre class="programlisting">CREATE OR REPLACE FUNCTION cs_update_referrer_type_proc() RETURNS void AS $func$
DECLARE
    CURSOR referrer_keys IS
        SELECT * FROM cs_referrer_keys
        ORDER BY try_order;
    func_body text;
    func_cmd text;
BEGIN
    func_body := 'BEGIN' ;

    FOR referrer_key IN SELECT * FROM cs_referrer_keys ORDER BY try_order LOOP
	func_body := func_body ||
	' IF v_' || referrer_key.kind
	|| ' LIKE ' || quote_literal(referrer_key.key_string)
	|| ' THEN RETURN ' || quote_literal(referrer_key.referrer_type)
	|| '; END IF;' ;
    END LOOP;

    func_body := func_body || ' RETURN NULL; END;';

    func_cmd :=
	'CREATE OR REPLACE FUNCTION cs_find_referrer_type(v_host varchar,
	v_domain varchar,
	v_url varchar)
	RETURNS varchar AS '
	|| quote_literal(func_body)
	|| ' LANGUAGE plpgsql;' ;

	EXECUTE func_cmd;
END;
$func$ LANGUAGE plpgsql;
    </pre><p>
    Notez comment le corps de la fonction est construit séparément et est passé
    au travers de <code class="literal">quote_literal</code> pour doubler tout symbole
    guillemet qu'il peut contenir. Cette technique est nécessaire parce que
    nous ne pouvons pas utiliser à coup sûr les guillemets dollar pour
    définir la nouvelle fonction : nous ne sommes pas sûr de savoir
    quelle chaîne sera interpolée à partir du champ
    <code class="structfield">referrer_key.key_string</code> (nous supposons ici que ce
    <code class="structfield">referrer_key.kind</code> vaut à coup sûr <code class="literal">host</code>,
    <code class="literal">domain</code> ou <code class="literal">url</code> mais
    <code class="structfield">referrer_key.key_string</code> pourrait valoir autre chose, il
    pourrait contenir en particulier des signes dollar). Cette fonction est
    en fait une amélioration de l'original Oracle parce qu'il ne
    génèrera pas de code cassé quand <code class="structfield">referrer_key.key_string</code>
    ou <code class="structfield">referrer_key.referrer_type</code> contient des guillemets.
   </p></div></div><br class="example-break" /><p>
   L'<a class="xref" href="plpgsql-porting.html#PLPGSQL-PORTING-EX3" title="Exemple 43.11. Portage d'une procédure avec manipulation de chaînes et paramètres OUT de PL/SQL vers PL/pgSQL">Exemple 43.11</a> montre comment porter une fonction
   ayant des paramètres <code class="literal">OUT</code> et effectuant des manipulations de
   chaînes.
   <span class="productname">PostgreSQL</span> n'a pas de fonction <code class="function">instr</code>
   intégrée mais vous pouvez en créer une en utilisant une combinaison
   d'autres fonctions. Dans la <a class="xref" href="plpgsql-porting.html#PLPGSQL-PORTING-APPENDIX" title="43.13.3. Annexe">Section 43.13.3</a>, il
   y a une implémentation <span class="application">PL/pgSQL</span>
   d'<code class="function">instr</code> que vous pouvez utiliser pour faciliter votre
   portage.
  </p><div class="example" id="PLPGSQL-PORTING-EX3"><p class="title"><strong>Exemple 43.11. Portage d'une procédure avec manipulation de chaînes et paramètres
    <code class="literal">OUT</code> de <span class="application">PL/SQL</span> vers
    <span class="application">PL/pgSQL</span></strong></p><div class="example-contents"><p>
    La procédure <span class="productname">Oracle</span> suivante est utilisée pour
    analyser une URL et renvoyer plusieurs éléments (hôte, chemin et requête).
    Les fonctions <span class="application">PL/pgSQL</span> ne peuvent renvoyer
    qu'une seule valeur.
   </p><p>
    Voici la version Oracle :
    </p><pre class="programlisting">CREATE OR REPLACE PROCEDURE cs_parse_url(
    v_url IN VARCHAR2,
    v_host OUT VARCHAR2,  -- Celle-ci sera passée en retour
    v_path OUT VARCHAR2,  -- Celle-là aussi
    v_query OUT VARCHAR2) -- Et celle-là
IS
    a_pos1 INTEGER;
    a_pos2 INTEGER;
BEGIN
    v_host := NULL;
    v_path := NULL;
    v_query := NULL;
    a_pos1 := instr(v_url, '//');

    IF a_pos1 = 0 THEN
        RETURN;
    END IF;
    a_pos2 := instr(v_url, '/', a_pos1 + 2);
    IF a_pos2 = 0 THEN
        v_host := substr(v_url, a_pos1 + 2);
        v_path := '/';
        RETURN;
    END IF;

    v_host := substr(v_url, a_pos1 + 2, a_pos2 - a_pos1 - 2);
    a_pos1 := instr(v_url, '?', a_pos2 + 1);

    IF a_pos1 = 0 THEN
        v_path := substr(v_url, a_pos2);
        RETURN;
    END IF;

    v_path := substr(v_url, a_pos2, a_pos1 - a_pos2);
    v_query := substr(v_url, a_pos1 + 1);
END;
/
show errors;
    </pre><p>
   </p><p>
    Voici une traduction possible en <span class="application">PL/pgSQL</span> :
    </p><pre class="programlisting">CREATE OR REPLACE FUNCTION cs_parse_url(
    v_url IN VARCHAR,
    v_host OUT VARCHAR,  -- This will be passed back
    v_path OUT VARCHAR,  -- This one too
    v_query OUT VARCHAR) -- And this one
AS $$
DECLARE
    a_pos1 INTEGER;
    a_pos2 INTEGER;
BEGIN
    v_host := NULL;
    v_path := NULL;
    v_query := NULL;
    a_pos1 := instr(v_url, '//');

    IF a_pos1 = 0 THEN
        RETURN;
    END IF;
    a_pos2 := instr(v_url, '/', a_pos1 + 2);
    IF a_pos2 = 0 THEN
        v_host := substr(v_url, a_pos1 + 2);
        v_path := '/';
        RETURN;
    END IF;

    v_host := substr(v_url, a_pos1 + 2, a_pos2 - a_pos1 - 2);
    a_pos1 := instr(v_url, '?', a_pos2 + 1);

    IF a_pos1 = 0 THEN
        v_path := substr(v_url, a_pos2);
        RETURN;
    END IF;

    v_path := substr(v_url, a_pos2, a_pos1 - a_pos2);
    v_query := substr(v_url, a_pos1 + 1);
END;
$$ LANGUAGE plpgsql;
    </pre><p>

    Cette fonction pourrait être utilisée ainsi :
    </p><pre class="programlisting">SELECT * FROM cs_parse_url('http://foobar.com/query.cgi?baz');</pre><p>
    </p></div></div><br class="example-break" /><p>
    L'<a class="xref" href="plpgsql-porting.html#PLPGSQL-PORTING-EX4" title="Exemple 43.12. Portage d'une procédure de PL/SQL vers PL/pgSQL">Exemple 43.12</a> montre comment porter une procédure qui utilise
    de nombreuses fonctionnalités spécifiques à Oracle.
   </p><div class="example" id="PLPGSQL-PORTING-EX4"><p class="title"><strong>Exemple 43.12. Portage d'une procédure de <span class="application">PL/SQL</span> vers <span class="application">PL/pgSQL</span></strong></p><div class="example-contents"><p>
     La version Oracle :

</p><pre class="programlisting">CREATE OR REPLACE PROCEDURE cs_create_job(v_job_id IN INTEGER) IS
    a_running_job_count INTEGER;
BEGIN
    LOCK TABLE cs_jobs IN EXCLUSIVE MODE;

    SELECT count(*) INTO a_running_job_count FROM cs_jobs WHERE end_stamp IS NULL;

    IF a_running_job_count &gt; 0 THEN
        COMMIT; -- free lock
        raise_application_error(-20000, 'Unable to create a new job: a job is currently running.');
    END IF;

    DELETE FROM cs_active_job;
    INSERT INTO cs_active_job(job_id) VALUES (v_job_id);

    BEGIN
        INSERT INTO cs_jobs (job_id, start_stamp) VALUES (v_job_id, sysdate);
        EXCEPTION
	  WHEN dup_val_on_index THEN NULL; -- ne vous inquietez pas si cela existe déjà
    END;
    COMMIT;
END;
/
show errors
    </pre><p>
   </p><p>
    Voici comment nous pourrions porter cette procédure vers
    <span class="application">PL/pgSQL</span> :

    </p><pre class="programlisting">CREATE OR REPLACE PROCEDURE cs_create_job(v_job_id integer) AS $$
DECLARE
  a_running_job_count integer;
BEGIN
  LOCK TABLE cs_jobs IN EXCLUSIVE MODE;

  SELECT count(*) INTO a_running_job_count FROM cs_jobs WHERE end_stamp IS NULL;

  IF a_running_job_count &gt; 0 THEN
    COMMIT; -- free lock
    RAISE EXCEPTION 'Unable to create a new job: a job is currently running'; -- <span id="co.plpgsql-porting-raise"></span>(1)
  END IF;

  DELETE FROM cs_active_job;
  INSERT INTO cs_active_job(job_id) VALUES (v_job_id);

  BEGIN
    INSERT INTO cs_jobs (job_id, start_stamp) VALUES (v_job_id, now());
  EXCEPTION
    WHEN unique_violation THEN -- <span id="co.plpgsql-porting-exception"></span>(2)
    -- ne vous inquietez pas si cela existe déjà
  END;
  COMMIT;
END;
$$ LANGUAGE plpgsql;
    </pre><p>

    </p><div class="calloutlist"><table border="0" summary="Callout list"><tr><td width="5%" valign="top" align="left"><p><a href="#co.plpgsql-porting-raise">(1)</a> </p></td><td valign="top" align="left"><p>
       La syntaxe de <code class="literal">RAISE</code> est considérablement différente de
       l'instruction Oracle similaire, bien que le cas basique du
       <code class="literal">RAISE</code>
       <em class="replaceable"><code>nom_exception</code></em> fonctionne de
       façon similaire.
      </p></td></tr><tr><td width="5%" valign="top" align="left"><p><a href="#co.plpgsql-porting-exception">(2)</a> </p></td><td valign="top" align="left"><p>
       Les noms d'exceptions supportées par <span class="application">PL/pgSQL</span> sont
       différents de ceux d'Oracle. L'ensemble de noms d'exceptions intégré
       est plus important (voir l'<a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>).
       Il n'existe actuellement pas de façon de déclarer des noms
       d'exceptions définis par l'utilisateur,
       bien que vous puissiez aussi ignorer les valeurs SQLSTATE choisies par l'utilisateur.
      </p></td></tr></table></div><p>
   </p></div></div><br class="example-break" /></div>

### 43\.13\.2\. Autres choses à surveiller { id="PLPGSQL-PORTING-OTHER" }

<div class="pgContent"><p>
   Cette section explique quelques autres choses à surveiller quand on effectue
   un portage de fonctions <span class="application">PL/SQL</span> Oracle vers PostgreSQL.
  </p></div>

#### 43\.13\.2\.1\. Annulation implicite après une exception { id="PLPGSQL-PORTING-EXCEPTIONS" }

<div class="pgContent"><p>
    Dans <span class="application">PL/pgSQL</span>, quand une exception est récupérée par une
    clause <code class="literal">EXCEPTION</code>, toutes les modifications de la base de
    données depuis le bloc <code class="literal">BEGIN</code> sont automatiquement annulées.
    C'est-à-dire que le comportement est identique à celui obtenu à partir
    d'Oracle avec :

    </p></div>

```sql
BEGIN
SAVEPOINT s1;
... code ici ...
EXCEPTION
WHEN ... THEN
ROLLBACK TO s1;
... code ici ...
WHEN ... THEN
ROLLBACK TO s1;
... code ici ...
END;
```

<div class="pgContent"><p>

      Si vous traduisez une procédure d'Oracle qui utilise
      <code class="command">SAVEPOINT</code> et <code class="command">ROLLBACK TO</code> dans ce style, votre
      tâche est facile : omettez <code class="command">SAVEPOINT</code> et
      <code class="command">ROLLBACK TO</code>. Si vous avez une procédure qui utilise
      <code class="command">SAVEPOINT</code> et <code class="command">ROLLBACK TO</code> d'une façon différente,
      alors un peu de réflexion supplémentaire sera nécessaire.
     </p></div>

#### 43\.13\.2\.2\. <code class="command">EXECUTE</code> { id="PLPGSQL-PORTING-OTHER-EXECUTE" }

<div class="pgContent"><p>
     La version <span class="application">PL/pgSQL</span> d'<code class="command">EXECUTE</code> fonctionne de façon
     similaire à la version <span class="application">PL/SQL</span> mais vous devez vous rappeler
     d'utiliser <code class="function">quote_literal</code> et
     <code class="function">quote_ident</code> comme décrit dans la <a class="xref" href="plpgsql-statements.html#PLPGSQL-STATEMENTS-EXECUTING-DYN" title="43.5.4. Exécuter des commandes dynamiques">Section 43.5.4</a>.  Les constructions de type
     <code class="literal">EXECUTE 'SELECT * FROM $1';</code> ne fonctionneront pas de
     façon fiable à moins d'utiliser ces fonctions.
    </p></div>

#### 43\.13\.2\.3\. Optimisation des fonctions <span class="application">PL/pgSQL</span> { id="PLPGSQL-PORTING-OPTIMIZATION" }

<div class="pgContent"><p>
     <span class="productname">PostgreSQL</span> vous donne deux modificateurs de création de
     fonctions pour optimiser l'exécution : la <span class="quote">« <span class="quote">volatilité</span> »</span>
     (la fonction renvoie toujours le même
     résultat quand on lui donne les mêmes arguments) et la <span class="quote">« <span class="quote">rigueur</span> »</span> (une
     fonction renvoie NULL si tous ses arguments sont NULL).  Consultez la
     page de référence de <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> pour les détails.
    </p><p>
     Pour faire usage de ces attributs d'optimisation, votre instruction
     <code class="command">CREATE FUNCTION</code> devrait ressembler à ceci :

</p></div>

```sql
CREATE FUNCTION foo(...) RETURNS integer AS $$
...
$$ LANGUAGE plpgsql STRICT IMMUTABLE;
    
```

<div class="pgContent"><p>
   </p></div>

### 43\.13\.3\. Annexe { id="PLPGSQL-PORTING-APPENDIX" }

<div class="pgContent"><p>
   Cette section contient le code d'un ensemble de fonctions <code class="function">instr</code>
   compatible Oracle que vous pouvez utiliser pour simplifier vos efforts de portage.
  </p><a id="id-1.8.8.15.8.3" class="indexterm"></a><a id="id-1.8.8.15.8.4" class="indexterm"></a></div>

```sql
--
-- fonctions instr qui reproduisent l'équivalent Oracle
-- Syntaxe : instr(string1, string2 [, n [, m]])
-- où [] signifie paramètre optionnel.
--
-- Cherche string1 en commençant par le  n-ième caractère pour la m-ième occurrence
-- de string2.  Si n est négatif, cherche en sens inverse, en commençant au caractère
-- en position abs(n) à partir de la fin de string1.
-- If n n'est pas fourni, suppose 1 (la recherche commence au premier caractère).
-- Si m n'est pas fourni, suppose 1 (la recherche commence au premier caractère).
-- Renvoie l'index de début de string2 dans string1, ou 0 si string2 n'est pas trouvé.
--

CREATE FUNCTION instr(varchar, varchar) RETURNS integer AS $$
BEGIN
    RETURN instr($1, $2, 1);
END;
$$ LANGUAGE plpgsql STRICT IMMUTABLE;


CREATE FUNCTION instr(string varchar, string_to_search_for varchar,
                      beg_index integer)
RETURNS integer AS $$
DECLARE
    pos integer NOT NULL DEFAULT 0;
    temp_str varchar;
    beg integer;
    length integer;
    ss_length integer;
BEGIN
    IF beg_index > 0 THEN
        temp_str := substring(string FROM beg_index);
        pos := position(string_to_search_for IN temp_str);

        IF pos = 0 THEN
            RETURN 0;
        ELSE
            RETURN pos + beg_index - 1;
        END IF;
    ELSIF beg_index < 0 THEN
        ss_length := char_length(string_to_search_for);
        length := char_length(string);
        beg := length + 1 + beg_index;

        WHILE beg > 0 LOOP
            temp_str := substring(string FROM beg FOR ss_length);
            IF string_to_search_for = temp_str THEN
                RETURN beg;
            END IF;

            beg := beg - 1;
        END LOOP;

        RETURN 0;
    ELSE
        RETURN 0;
    END IF;
END;
$$ LANGUAGE plpgsql STRICT IMMUTABLE;


CREATE FUNCTION instr(string varchar, string_to_search_for varchar,
                      beg_index integer, occur_index integer)
RETURNS integer AS $$
DECLARE
    pos integer NOT NULL DEFAULT 0;
    occur_number integer NOT NULL DEFAULT 0;
    temp_str varchar;
    beg integer;
    i integer;
    length integer;
    ss_length integer;
BEGIN
    IF occur_index <= 0 THEN
        RAISE 'argument ''%'' is out of range', occur_index
          USING ERRCODE = '22003';
    END IF;

    IF beg_index > 0 THEN
        beg := beg_index - 1;
        FOR i IN 1..occur_index LOOP
            temp_str := substring(string FROM beg + 1);
            pos := position(string_to_search_for IN temp_str);
            IF pos = 0 THEN
                RETURN 0;
            END IF;
            beg := beg + pos;
        END LOOP;

        RETURN beg;
    ELSIF beg_index < 0 THEN
        ss_length := char_length(string_to_search_for);
        length := char_length(string);
        beg := length + 1 + beg_index;

        WHILE beg > 0 LOOP
            temp_str := substring(string FROM beg FOR ss_length);
            IF string_to_search_for = temp_str THEN
                occur_number := occur_number + 1;
                IF occur_number = occur_index THEN
                    RETURN beg;
                END IF;
            END IF;

            beg := beg - 1;
        END LOOP;

        RETURN 0;
    ELSE
        RETURN 0;
    END IF;
END;
$$ LANGUAGE plpgsql STRICT IMMUTABLE;

  
```

<div class="pgContent"><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plpgsql-development-tips.html" title="43.12. Astuces pour développer en PL/pgSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 43.12. Astuces pour développer en PL/pgSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/plpgsql-porting.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Chapitre 44. PL/Tcl  --  Langage de procédures Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/plpgsql-porting.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plpgsql.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
