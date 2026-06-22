const appState = {

    tenant: {
        id: "eqisi",
        display_name: "Excel Quality Integrated Solutions Inc.",       
        assets: {
            header_logo_url: "assets/images/header_logo.png",
            logo_url: "assets/images/logo.png"        
        },
        signatory: {
            name: "JOHN DOE",            
            title: "Authorized Signatory",           
            signature_url: "assets/images/signature.png"    
        }
    },

    employee: {
         id_number: '00000000',
        first_name: 'JUAN',
        last_name: 'DELA CRUZ',
        middle_initial: 'S',
        suffix: '',
        position: 'POSITION',
        photo_url: 'assets/images/placeholder.png',
        address_line1: 'ADDRESS LINE 1',
        address_line2: 'ADDRESS LINE 2',
        address_line3: 'CITY PROVINCE',
        is_temporary: false,
        contract_end_date: null,
        emergency_contact: {
        name: 'CONTACT NAME',
        number: '09000000000'
        }
    },

    ui: {
        active_side: "front",
        is_loading: false,
        pdf_generating: false
    },
    id_control_no: null

}
const defaultEmployeeState = {
    id_number: '00000000',
    first_name: 'JUAN',
    last_name: 'DELA CRUZ',
    middle_initial: 'S',
    suffix: '',
    position: 'POSITION',
    photo_url: 'assets/images/placeholder.png',
    address_line1: 'ADDRESS LINE 1',
    address_line2: 'ADDRESS LINE 2',
    address_line3: 'CITY PROVINCE',
    is_temporary: false,
    contract_end_date: null,
    emergency_contact: {
        name: 'CONTACT NAME',
        number: '09000000000'
    },  
    id_control_no: null
}

const defaultTenantState = {
    display_name: "Company Name",
    assets: {
        header_logo_url: "assets/images/header_logo.png",
        logo_url: "assets/images/logo.png"
    },
    signatory: {
        name: "JOHN DOE",
        title: "Authorized Signatory",
        signature_url: "assets/images/signature.png"
    }
};