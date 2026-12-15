// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkexclusive_1_0.models;

import com.aliyun.tea.*;

public class ListPrivateStorageOpenAppsRequest extends TeaModel {
    @NameInMap("nextToken")
    public String nextToken;

    @NameInMap("pageSize")
    public Integer pageSize;

    public static ListPrivateStorageOpenAppsRequest build(java.util.Map<String, ?> map) throws Exception {
        ListPrivateStorageOpenAppsRequest self = new ListPrivateStorageOpenAppsRequest();
        return TeaModel.build(map, self);
    }

    public ListPrivateStorageOpenAppsRequest setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public ListPrivateStorageOpenAppsRequest setPageSize(Integer pageSize) {
        this.pageSize = pageSize;
        return this;
    }
    public Integer getPageSize() {
        return this.pageSize;
    }

}
