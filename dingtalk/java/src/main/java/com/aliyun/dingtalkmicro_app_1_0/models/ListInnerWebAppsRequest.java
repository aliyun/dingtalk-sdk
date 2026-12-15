// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkmicro_app_1_0.models;

import com.aliyun.tea.*;

public class ListInnerWebAppsRequest extends TeaModel {
    @NameInMap("app_type")
    public String appType;

    @NameInMap("offset")
    public Integer offset;

    @NameInMap("size")
    public Integer size;

    public static ListInnerWebAppsRequest build(java.util.Map<String, ?> map) throws Exception {
        ListInnerWebAppsRequest self = new ListInnerWebAppsRequest();
        return TeaModel.build(map, self);
    }

    public ListInnerWebAppsRequest setAppType(String appType) {
        this.appType = appType;
        return this;
    }
    public String getAppType() {
        return this.appType;
    }

    public ListInnerWebAppsRequest setOffset(Integer offset) {
        this.offset = offset;
        return this;
    }
    public Integer getOffset() {
        return this.offset;
    }

    public ListInnerWebAppsRequest setSize(Integer size) {
        this.size = size;
        return this;
    }
    public Integer getSize() {
        return this.size;
    }

}
