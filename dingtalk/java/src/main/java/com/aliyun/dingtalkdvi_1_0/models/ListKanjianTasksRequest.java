// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListKanjianTasksRequest extends TeaModel {
    /**
     * <strong>example:</strong>
     * <p>aWQ6MTAw</p>
     */
    @NameInMap("cursor")
    public String cursor;

    /**
     * <strong>example:</strong>
     * <p>10</p>
     */
    @NameInMap("pageSize")
    public Long pageSize;

    public static ListKanjianTasksRequest build(java.util.Map<String, ?> map) throws Exception {
        ListKanjianTasksRequest self = new ListKanjianTasksRequest();
        return TeaModel.build(map, self);
    }

    public ListKanjianTasksRequest setCursor(String cursor) {
        this.cursor = cursor;
        return this;
    }
    public String getCursor() {
        return this.cursor;
    }

    public ListKanjianTasksRequest setPageSize(Long pageSize) {
        this.pageSize = pageSize;
        return this;
    }
    public Long getPageSize() {
        return this.pageSize;
    }

}
