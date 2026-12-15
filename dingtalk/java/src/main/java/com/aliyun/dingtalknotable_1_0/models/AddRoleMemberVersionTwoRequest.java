// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalknotable_1_0.models;

import com.aliyun.tea.*;

public class AddRoleMemberVersionTwoRequest extends TeaModel {
    @NameInMap("roleMemberList")
    public java.util.List<AddRoleMemberVersionTwoRequestRoleMemberList> roleMemberList;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>union_id</p>
     */
    @NameInMap("operatorId")
    public String operatorId;

    public static AddRoleMemberVersionTwoRequest build(java.util.Map<String, ?> map) throws Exception {
        AddRoleMemberVersionTwoRequest self = new AddRoleMemberVersionTwoRequest();
        return TeaModel.build(map, self);
    }

    public AddRoleMemberVersionTwoRequest setRoleMemberList(java.util.List<AddRoleMemberVersionTwoRequestRoleMemberList> roleMemberList) {
        this.roleMemberList = roleMemberList;
        return this;
    }
    public java.util.List<AddRoleMemberVersionTwoRequestRoleMemberList> getRoleMemberList() {
        return this.roleMemberList;
    }

    public AddRoleMemberVersionTwoRequest setOperatorId(String operatorId) {
        this.operatorId = operatorId;
        return this;
    }
    public String getOperatorId() {
        return this.operatorId;
    }

    public static class AddRoleMemberVersionTwoRequestRoleMemberList extends TeaModel {
        @NameInMap("memberId")
        public String memberId;

        @NameInMap("memberIdBelongOrgId")
        public Long memberIdBelongOrgId;

        @NameInMap("memberType")
        public String memberType;

        @NameInMap("roleId")
        public String roleId;

        public static AddRoleMemberVersionTwoRequestRoleMemberList build(java.util.Map<String, ?> map) throws Exception {
            AddRoleMemberVersionTwoRequestRoleMemberList self = new AddRoleMemberVersionTwoRequestRoleMemberList();
            return TeaModel.build(map, self);
        }

        public AddRoleMemberVersionTwoRequestRoleMemberList setMemberId(String memberId) {
            this.memberId = memberId;
            return this;
        }
        public String getMemberId() {
            return this.memberId;
        }

        public AddRoleMemberVersionTwoRequestRoleMemberList setMemberIdBelongOrgId(Long memberIdBelongOrgId) {
            this.memberIdBelongOrgId = memberIdBelongOrgId;
            return this;
        }
        public Long getMemberIdBelongOrgId() {
            return this.memberIdBelongOrgId;
        }

        public AddRoleMemberVersionTwoRequestRoleMemberList setMemberType(String memberType) {
            this.memberType = memberType;
            return this;
        }
        public String getMemberType() {
            return this.memberType;
        }

        public AddRoleMemberVersionTwoRequestRoleMemberList setRoleId(String roleId) {
            this.roleId = roleId;
            return this;
        }
        public String getRoleId() {
            return this.roleId;
        }

    }

}
