// MLM System JavaScript
// Tree interaction functions

document.addEventListener('DOMContentLoaded', function() {
    console.log('MLM System loaded');
});

function toggleNode(element) {
    const treeNode = element.closest('.tree-node');
    const children = treeNode.querySelector('.tree-children');
    
    if (children) {
        if (children.style.display === 'none') {
            children.style.display = 'block';
            element.textContent = '▼';
        } else {
            children.style.display = 'none';
            element.textContent = '▶';
        }
    }
}

function expandAll() {
    const allChildren = document.querySelectorAll('.tree-children');
    const allToggles = document.querySelectorAll('.toggle-btn');
    
    allChildren.forEach(child => {
        child.style.display = 'block';
    });
    
    allToggles.forEach(toggle => {
        toggle.textContent = '▼';
    });
}

function collapseAll() {
    const allChildren = document.querySelectorAll('.tree-children');
    const allToggles = document.querySelectorAll('.toggle-btn');
    
    allChildren.forEach(child => {
        child.style.display = 'none';
    });
    
    allToggles.forEach(toggle => {
        toggle.textContent = '▶';
    });
}