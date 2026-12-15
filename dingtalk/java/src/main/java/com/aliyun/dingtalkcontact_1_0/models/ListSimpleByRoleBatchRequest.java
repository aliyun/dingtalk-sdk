// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class ListSimpleByRoleBatchRequest extends TeaModel {
    @NameInMap("offset")
    public Integer offset;

    @NameInMap("permissionCode")
    public String permissionCode;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("roleIds")
    public java.util.List<Long> roleIds;

    @NameInMap("size")
    public Integer size;

    public static ListSimpleByRoleBatchRequest build(java.util.Map<String, ?> map) throws Exception {
        ListSimpleByRoleBatchRequest self = new ListSimpleByRoleBatchRequest();
        return TeaModel.build(map, self);
    }

    public ListSimpleByRoleBatchRequest setOffset(Integer offset) {
        this.offset = offset;
        return this;
    }
    public Integer getOffset() {
        return this.offset;
    }

    public ListSimpleByRoleBatchRequest setPermissionCode(String permissionCode) {
        this.permissionCode = permissionCode;
        return this;
    }
    public String getPermissionCode() {
        return this.permissionCode;
    }

    public ListSimpleByRoleBatchRequest setRoleIds(java.util.List<Long> roleIds) {
        this.roleIds = roleIds;
        return this;
    }
    public java.util.List<Long> getRoleIds() {
        return this.roleIds;
    }

    public ListSimpleByRoleBatchRequest setSize(Integer size) {
        this.size = size;
        return this;
    }
    public Integer getSize() {
        return this.size;
    }

}
