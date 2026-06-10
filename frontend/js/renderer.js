
function resolvePath(obj, path) {
    return path.split('.').reduce(function(current, key) {
        return current ? current[key] : null;
    }, obj);
}


// ─── MAIN RENDER FUNCTION ────────────────────────────────────
function renderCard() {

    // STEP 1: inject text fields
    const textFields = document.querySelectorAll('[data-field]');
    
    textFields.forEach(function(element) {
        const path = element.getAttribute('data-field');
        const value = resolvePath(appState, path);
        if (value !== null && value !== undefined) {
            element.textContent = value;

            // overflow protection — applies to long string fields
            const length = value.toString().length;
            if (length < 25) {
                element.classList.add('text-normal');
            } else if (length < 40) {
                element.classList.add('text-medium');
            } else {
                element.classList.add('text-small');
            }
        }
    });
     textFields.forEach(function(element) {
        const path = element.getAttribute('data-field');
        const value = resolvePath(appState, path);
        const emp = appState.employee;
        const fullName = [
            emp.first_name,
            emp.middle_initial ? emp.middle_initial + '.' : '',
            emp.last_name,
            emp.suffix || ''
        ].filter(Boolean).join(' ');
        const nameEl = document.getElementById('display-full-name');
if (nameEl) nameEl.textContent = fullName;
        if (value !== null && value !== undefined) {
            element.textContent = value;

            // overflow protection — applies to long string fields
            const length = value.toString().length;
            if (length < 25) {
                element.classList.add('text-normal');
            } else if (length < 40) {
                element.classList.add('text-medium');
            } else {
                element.classList.add('text-small');
            }
        }
    });
        const controlEl = document.querySelector('.control-number');
        if (controlEl) {
            controlEl.textContent = appState.employee.id_control_no || '000000000000';
        }

 textFields.forEach(function(element) {
        const path = element.getAttribute('data-field');
        const value = resolvePath(appState, path);
        const emp = appState.employee;
        const fullName = [
            emp.first_name,
            emp.middle_initial ? emp.middle_initial + '.' : '',
            emp.last_name,
            emp.suffix || ''
        ].filter(Boolean).join(' ');
        const nameEl = document.getElementById('display-full-name');
if (nameEl) nameEl.textContent = fullName;
        if (value !== null && value !== undefined) {
            element.textContent = value;

            // overflow protection — applies to long string fields
            const length = value.toString().length;
            if (length < 25) {
                element.classList.add('text-normal');
            } else if (length < 40) {
                element.classList.add('text-medium');
            } else {
                element.classList.add('text-small');
            }
        }
    });
    const emp = appState.employee;
    const fullName = [
        emp.first_name,
        emp.middle_initial ? emp.middle_initial + '.' : '',
        emp.last_name,
        emp.suffix || ''
    ].filter(Boolean).join(' ');
    
        document.querySelectorAll('[data-field]').forEach(function(element) {
            if (!element.textContent.trim()) {
                element.innerHTML = '&nbsp;';
            }
        });

    const nameEl = document.getElementById('display-full-name');
    if (nameEl) nameEl.textContent = fullName;
    
        const tempNotice = document.getElementById('temp-notice');
        if (tempNotice) {
            if (appState.employee.is_temporary && appState.employee.contract_end_date) {
                tempNotice.style.display = 'block';
                tempNotice.innerHTML = `TEMPORARY ID ONLY<br>VALID UNTIL ${appState.employee.contract_end_date}`;
            } else {
                tempNotice.style.display = 'none';
            }
        }

    // STEP 2: inject image sources
    const imageFields = document.querySelectorAll('[data-src]');
    
    imageFields.forEach(function(element) {
        const path = element.getAttribute('data-src');
        const value = resolvePath(appState, path);

        if (path === 'employee.hr_rec_image') {
            element.src = value || appState.employee.photo_url || 'assets/images/placeholder.png';
        } else if (value !== null && value !== undefined) {
            element.src = value;
        }
    });
}


// ─── RUN ON LOAD ─────────────────────────────────────────────
renderCard();