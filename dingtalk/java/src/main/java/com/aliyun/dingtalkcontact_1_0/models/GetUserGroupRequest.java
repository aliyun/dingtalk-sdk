// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class GetUserGroupRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("groupCode")
    public String groupCode;

    public static GetUserGroupRequest build(java.util.Map<String, ?> map) throws Exception {
        GetUserGroupRequest self = new GetUserGroupRequest();
        return TeaModel.build(map, self);
    }

    public GetUserGroupRequest setGroupCode(String groupCode) {
        this.groupCode = groupCode;
        return this;
    }
    public String getGroupCode() {
        return this.groupCode;
    }

}
