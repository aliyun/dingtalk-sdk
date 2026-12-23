<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vim_1_0\Models\ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody;

use AlibabaCloud\Tea\Model;

class groupList extends Model
{
    /**
     * @var int
     */
    public $archiveOpenTime;

    /**
     * @var int
     */
    public $createTime;

    /**
     * @var string
     */
    public $groupType;

    /**
     * @var string
     */
    public $openConversationId;

    /**
     * @var string
     */
    public $ownerUserId;

    /**
     * @var string
     */
    public $title;
    protected $_name = [
        'archiveOpenTime' => 'archiveOpenTime',
        'createTime' => 'createTime',
        'groupType' => 'groupType',
        'openConversationId' => 'openConversationId',
        'ownerUserId' => 'ownerUserId',
        'title' => 'title',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->archiveOpenTime) {
            $res['archiveOpenTime'] = $this->archiveOpenTime;
        }
        if (null !== $this->createTime) {
            $res['createTime'] = $this->createTime;
        }
        if (null !== $this->groupType) {
            $res['groupType'] = $this->groupType;
        }
        if (null !== $this->openConversationId) {
            $res['openConversationId'] = $this->openConversationId;
        }
        if (null !== $this->ownerUserId) {
            $res['ownerUserId'] = $this->ownerUserId;
        }
        if (null !== $this->title) {
            $res['title'] = $this->title;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return groupList
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['archiveOpenTime'])) {
            $model->archiveOpenTime = $map['archiveOpenTime'];
        }
        if (isset($map['createTime'])) {
            $model->createTime = $map['createTime'];
        }
        if (isset($map['groupType'])) {
            $model->groupType = $map['groupType'];
        }
        if (isset($map['openConversationId'])) {
            $model->openConversationId = $map['openConversationId'];
        }
        if (isset($map['ownerUserId'])) {
            $model->ownerUserId = $map['ownerUserId'];
        }
        if (isset($map['title'])) {
            $model->title = $map['title'];
        }

        return $model;
    }
}
